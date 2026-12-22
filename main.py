import time
import threading
from datetime import datetime, timedelta
import config
import database
from scraper import PIBScraper
import agent as agent_module
from agent import UPSCNewsAgent
from telegram_notifier import TelegramNotifier
import media_verifier

_PIPELINE_LOCK = threading.Lock()

def run_pipeline(force: bool = True, cooldown_seconds: int = 0):
    """
    Executes one complete monitoring and analysis cycle with strict deduplication:
    1. Enforces thread lock + optional cooldown (prevents Render sleep/wake duplicate dumps)
    2. Checks PRID, canonical URL, and normalized title BEFORE fetching & BEFORE broadcasting
    3. Saves only genuinely new articles and sends Telegram alerts strictly once per news item
    """
    if not _PIPELINE_LOCK.acquire(blocking=False):
        print("[Pipeline] Skipping overlapping cycle; another pipeline run is active.")
        return {"skipped": True, "processed": 0, "relevant": 0}

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        database.init_db()

        if not force and cooldown_seconds > 0:
            last_ts_raw = database.get_meta("last_pipeline_run_ts", "0")
            try:
                elapsed = time.time() - float(last_ts_raw)
                if elapsed < cooldown_seconds:
                    print(f"[{timestamp}] [Pipeline] Cooldown active ({int(elapsed)}s < {cooldown_seconds}s). Skipping duplicate cycle.")
                    return {"skipped": True, "processed": 0, "relevant": 0}
            except Exception:
                pass

        print(f"\n[{timestamp}] --- Starting PIB UPSC Monitor Cycle ---")
        scraper = PIBScraper()
        agent = UPSCNewsAgent()
        notifier = TelegramNotifier()

        # 1. Fetch releases from multiple official & reputed sources
        pib_releases = scraper.fetch_latest_releases_from_rss()
        for p in pib_releases:
            p["source_name"] = "PIB (Official)"

        pm_releases = scraper.fetch_pm_india_updates(limit=4)
        mkb_releases = scraper.fetch_mann_ki_baat_episodes(limit=3)
        kar_releases = scraper.fetch_karnataka_news(limit=10)
        news_releases = scraper.fetch_reputed_newspapers(limit=24)

        all_items = pib_releases + pm_releases + mkb_releases + kar_releases + news_releases
        print(f"[{timestamp}] Aggregated {len(all_items)} total items (PIB: {len(pib_releases)}, PM Visits/Cabinet: {len(pm_releases)}, Mann Ki Baat: {len(mkb_releases)}, Karnataka: {len(kar_releases)}, Newspapers: {len(news_releases)}).")

        processed = 0
        relevant_found = 0
        batch_seen_urls = set()
        batch_seen_titles = set()

        for item in all_items:
            try:
                prid = item["pib_id"]
                link = item["link"]
                title = item["title"]
                source_name = item.get("source_name", "PIB (Official)")

                norm_u = database.normalize_url(link)
                norm_t = database.normalize_title(title)

                # In-batch deduplication (handles same story appearing in multiple RSS feeds)
                if (norm_u and norm_u in batch_seen_urls) or (norm_t and len(norm_t) >= 12 and norm_t in batch_seen_titles):
                    continue

                # Strict DB deduplication BEFORE heavy network/AI calls
                if database.is_article_duplicate(prid, link, title):
                    continue

                if norm_u:
                    batch_seen_urls.add(norm_u)
                if norm_t and len(norm_t) >= 12:
                    batch_seen_titles.add(norm_t)

                print(f"\n[New Item ({source_name})] Processing: {title[:60]}...")

                # 2. Extract full text AND page media (never discard details["image_url"] or switched English title!)
                raw_img_candidate = item.get("image_url", "")
                effective_prid = prid
                resolved_title = title
                if "content" in item and len(item["content"]) > 100 and raw_img_candidate:
                    content = item["content"]
                    ministry = item.get("ministry", "Government of India")
                    actual_link = link
                    actual_date = item.get("published_date", "")
                elif link and "pib.gov.in" in link:
                    details = scraper.fetch_article_full_content(link)
                    if details.get("is_hindi_only"):
                        print(f"  -> ⏭ Skipping Hindi-only PIB release without English version: {prid}")
                        database.register_seen(prid, link, title)
                        continue
                    content = details.get("content") or item.get("content") or item.get("initial_desc", "")
                    ministry = details.get("ministry") or item.get("ministry", "Government of India")
                    actual_link = details.get("english_url") or link
                    actual_date = details.get("date") or item.get("published_date", "")
                    raw_img_candidate = details.get("image_url") or raw_img_candidate
                    if details.get("pib_id"):
                        effective_prid = details["pib_id"]
                    if details.get("title"):
                        resolved_title = details["title"]
                else:
                    enriched = scraper.enrich_news_page(link, raw_img_candidate, item.get("content") or item.get("initial_desc", ""))
                    content = enriched.get("content") or item.get("content") or item.get("initial_desc", "")
                    ministry = item.get("ministry", "Government of India")
                    actual_link = link
                    actual_date = item.get("published_date", "")
                    raw_img_candidate = enriched.get("image_url") or raw_img_candidate

                # Skip duplicate if switched English PRID/URL/Title was already published
                if database.is_article_duplicate(effective_prid, actual_link, resolved_title):
                    database.register_seen(prid, link, title)
                    continue
                raw_rss_prid = prid
                raw_rss_link = link
                prid = effective_prid

                # 3. Agentic AI Evaluation (using English-resolved title!)
                analysis = agent.analyze(title=resolved_title, ministry=ministry, content=content)
                is_relevant = analysis.get("is_relevant", False)

                # Use English-refined title, ministry and subject
                clean_title = analysis.get("title_en") or resolved_title
                clean_ministry = analysis.get("ministry_en") or ministry
                clean_subject = analysis.get("subject_group") or "General"
                clean_gs = analysis.get("gs_paper") or "GS-2"
                if clean_gs.strip().lower() == "none":
                    clean_gs = "GS-2"

                # 4. Overhead Flow Path Inspection & Live Online Image Resolution
                pillar_candidate = analysis.get("main_pillar", "National")
                subtopic_candidate = analysis.get("sub_topic", "General")

                overhead_check = media_verifier.OverheadInspector.inspect_and_clean_item(
                    title=clean_title,
                    content=content,
                    summary=analysis.get("short_summary", ""),
                    prelims=analysis.get("prelims_facts", ""),
                    mains=analysis.get("mains_pointer", ""),
                    source_name=source_name,
                    subject=clean_subject,
                    pillar=pillar_candidate,
                    raw_img=raw_img_candidate,
                    link=actual_link
                )

                verified_title = overhead_check["title"]
                verified_summary = overhead_check["short_summary"]
                verified_image = overhead_check["image_url"]

                # Final duplicate check on verified English headline before DB write & broadcast
                if database.is_article_duplicate(prid, actual_link, verified_title):
                    continue

                already_sent = database.was_telegram_sent(prid, actual_link, verified_title)

                # 5. Save to Database with Verified Image & Register Raw+Canonical Aliases
                database.save_article(
                    pib_id=prid,
                    title=verified_title,
                    ministry=clean_ministry,
                    link=actual_link,
                    raw_content=content,
                    is_relevant=is_relevant,
                    gs_paper=clean_gs,
                    subject_group=clean_subject,
                    short_summary=verified_summary,
                    prelims_facts=overhead_check["prelims_facts"],
                    mains_pointer=overhead_check["mains_pointer"],
                    published_date=actual_date,
                    main_pillar=pillar_candidate,
                    sub_topic=subtopic_candidate,
                    source_name=source_name,
                    image_url=verified_image
                )
                database.register_seen(raw_rss_prid, raw_rss_link, title)
                database.register_seen(prid, actual_link, verified_title)

                if is_relevant:
                    relevant_found += 1
                    print(f"  -> ✅ RELEVANT: Tagged as {clean_gs} [{clean_subject}] | {verified_title[:50]}...")
                    try:
                        fresh_mcq = agent.generate_mcq_for_article(
                            {
                                "pib_id": prid,
                                "title": verified_title,
                                "ministry": clean_ministry,
                                "gs_paper": clean_gs,
                                "subject_group": clean_subject,
                                "main_pillar": pillar_candidate,
                                "short_summary": verified_summary,
                                "prelims_facts": overhead_check["prelims_facts"],
                                "published_date": actual_date,
                            }
                        )
                        if fresh_mcq:
                            database.save_daily_mcq(fresh_mcq)
                    except Exception as e_mcq:
                        print(f"  -> [MCQ] Notice: {e_mcq}")

                    # 6. Send via Telegram Bot strictly ONCE per unique story
                    if notifier.is_configured() and not already_sent:
                        article_payload = {
                            "title": verified_title,
                            "ministry": clean_ministry,
                            "link": actual_link,
                            "youtube_link": item.get("youtube_link", ""),
                            "source_name": source_name,
                            "main_pillar": pillar_candidate,
                            "sub_topic": subtopic_candidate,
                            "gs_paper": clean_gs,
                            "subject_group": clean_subject,
                            "short_summary": verified_summary,
                            "prelims_facts": overhead_check["prelims_facts"],
                            "mains_pointer": overhead_check["mains_pointer"],
                            "image_url": verified_image
                        }
                        sent = notifier.send_article(article_payload)
                        if sent:
                            database.mark_telegram_sent(prid)
                else:
                    print(f"  -> ⏭ Filtered out: {analysis.get('relevance_reason', 'Not relevant to UPSC')}")

                processed += 1
            except Exception as item_err:
                print(f"[Pipeline] Error processing item: {item_err}")
                continue

        print(f"[{timestamp}] Cycle Finished. Processed {processed} new releases ({relevant_found} marked relevant for UPSC).")
        database.set_meta("last_pipeline_run_ts", str(time.time()))
        database.set_meta("last_ist_slot", get_current_ist_slot())

        # 7. Deduplicate & Run Overhead Inspector sweep
        try:
            removed_dups = database.deduplicate_all()
            if removed_dups:
                print(f"[Dedup] Cleaned {removed_dups} duplicate item(s).")
            print("[Overhead Inspector] Sweeping unverified records for health & image verification...")
            media_verifier.OverheadInspector.audit_and_repair_all(force_reverify_images=False, only_unverified=True)
            created_mcqs = agent_module.ensure_fresh_daily_mcqs(limit=12)
            if created_mcqs:
                print(f"[Daily MCQ] Generated {created_mcqs} fresh Prelims MCQ(s) from latest articles.")
        except Exception as e_ovh:
            print(f"[Overhead Inspector] Sweep notice: {e_ovh}")

        # 8. Auto-sync database to GitHub if token configured
        try:
            import sync_github
            tok = sync_github.get_github_token()
            if tok:
                print("[AutoSync] Syncing updated database to GitHub...")
                sync_github.push_file_to_github("pib_upsc.db", tok)
        except Exception as e_sync:
            print(f"[AutoSync] Skip sync: {e_sync}")

        return {"skipped": False, "processed": processed, "relevant": relevant_found}

    except Exception as pipe_err:
        print(f"[Pipeline] Execution cycle caught error: {pipe_err}")
        return {"skipped": False, "error": str(pipe_err)}
    finally:
        _PIPELINE_LOCK.release()

def get_current_ist_slot(now_utc: datetime = None) -> str:
    """
    Returns the active twice-daily IST extraction window identifier:
    - 'YYYY-MM-DD_AM' from 08:00 IST to 19:59 IST (Morning Batch)
    - 'YYYY-MM-DD_PM' from 20:00 IST onward (or previous day's PM before 08:00 IST)
    Works accurately regardless of server OS timezone (UTC on Render/GitHub or IST on Windows).
    """
    ref_utc = now_utc or datetime.utcnow()
    ist_now = ref_utc + timedelta(hours=5, minutes=30)
    if ist_now.hour < 8:
        prev_day = (ist_now - timedelta(days=1)).strftime("%Y-%m-%d")
        return f"{prev_day}_PM"
    elif ist_now.hour < 20:
        return f"{ist_now.strftime('%Y-%m-%d')}_AM"
    else:
        return f"{ist_now.strftime('%Y-%m-%d')}_PM"


def run_twice_daily_slot_if_due():
    """Runs automated extraction strictly once per AM (08:00 IST) and once per PM (20:00 IST) slot."""
    database.init_db()
    slot = get_current_ist_slot()
    last_slot = database.get_meta("last_ist_slot", "")
    if last_slot == slot:
        return {"skipped": True, "reason": "twice_daily_slot_done", "slot": slot, "processed": 0, "relevant": 0}

    res = run_pipeline(force=False, cooldown_seconds=14400)
    if not res.get("error"):
        database.set_meta("last_ist_slot", slot)
    return res


def main():
    database.init_db()
    print("=====================================================")
    print("  🏛 PIB UPSC Twice-Daily Agentic AI Monitor Started ")
    print("  Schedule: Twice Daily at 08:00 AM & 08:00 PM IST   ")
    print("=====================================================")

    # Check immediate slot on startup, then poll twice-daily IST windows every 5 minutes
    run_twice_daily_slot_if_due()

    while True:
        try:
            time.sleep(300)
            run_twice_daily_slot_if_due()
        except KeyboardInterrupt:
            print("\n[Monitor] Stopping background scheduler.")
            break
        except Exception as e:
            print(f"\n[Monitor] Unexpected error during loop: {e}")
            time.sleep(60)

if __name__ == "__main__":
    main()
