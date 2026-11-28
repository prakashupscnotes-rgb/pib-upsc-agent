import time
from datetime import datetime
import config
import database
from scraper import PIBScraper
from agent import UPSCNewsAgent
from telegram_notifier import TelegramNotifier
import media_verifier

def run_pipeline():
    """
    Executes one complete monitoring and analysis cycle:
    1. Fetches latest releases from PIB RSS
    2. Filters already processed articles
    3. Runs Agentic AI for UPSC relevance, GS classification & summary
    4. Saves to database
    5. Sends instant push notification via Telegram with direct PIB link
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n[{timestamp}] --- Starting PIB UPSC Monitor Cycle ---")

    try:
        database.init_db()
        scraper = PIBScraper()
        agent = UPSCNewsAgent()
        notifier = TelegramNotifier()

        # 1. Fetch releases from multiple official & reputed sources
        pib_releases = scraper.fetch_latest_releases_from_rss()
        for p in pib_releases:
            p["source_name"] = "PIB (Official)"

        pm_releases = scraper.fetch_pm_india_updates(limit=4)
        mkb_releases = scraper.fetch_mann_ki_baat_episodes(limit=3)
        kar_releases = scraper.fetch_karnataka_news(limit=4)
        news_releases = scraper.fetch_reputed_newspapers(limit=6)

        all_items = pib_releases + pm_releases + mkb_releases + kar_releases + news_releases
        print(f"[{timestamp}] Aggregated {len(all_items)} total items (PIB: {len(pib_releases)}, PM Visits/Cabinet: {len(pm_releases)}, Mann Ki Baat: {len(mkb_releases)}, Karnataka: {len(kar_releases)}, Newspapers: {len(news_releases)}).")

        processed = 0
        relevant_found = 0

        for item in all_items:
            try:
                prid = item["pib_id"]
                link = item["link"]
                title = item["title"]
                source_name = item.get("source_name", "PIB (Official)")

                # Check if already processed
                if database.is_article_processed(prid):
                    continue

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

                # Skip duplicate if switched English PRID was already ingested
                if effective_prid != prid and database.is_article_processed(effective_prid):
                    continue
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

                # 5. Save to Database with Verified Image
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

                if is_relevant:
                    relevant_found += 1
                    print(f"  -> ✅ RELEVANT: Tagged as {clean_gs} [{clean_subject}] | {verified_title[:50]}...")

                    # 6. Send via Telegram Bot (100% English)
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
                    if notifier.is_configured():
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

        # 7. Run Overhead Inspector periodic sweep across all DB articles
        try:
            print("[Overhead Inspector] Sweeping entire database for health & image verification...")
            media_verifier.OverheadInspector.audit_and_repair_all()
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

    except Exception as pipe_err:
        print(f"[Pipeline] Execution cycle caught error: {pipe_err}")

def main():
    database.init_db()
    print("=====================================================")
    print("  🏛 PIB UPSC Continuous Agentic AI Monitor Started  ")
    print(f"  Interval: Every {config.CHECK_INTERVAL_MINUTES} minutes")
    print("=====================================================")

    # Run immediate cycle on launch
    run_pipeline()

    # Continuous loop
    interval_seconds = config.CHECK_INTERVAL_MINUTES * 60
    while True:
        try:
            time.sleep(interval_seconds)
            run_pipeline()
        except KeyboardInterrupt:
            print("\n[Monitor] Stopping background scheduler.")
            break
        except Exception as e:
            print(f"\n[Monitor] Unexpected error during loop: {e}")
            time.sleep(60)

if __name__ == "__main__":
    main()
