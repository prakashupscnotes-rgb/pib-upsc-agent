"""
CHRONICLE // PULSE Data Serializer
Prepares structured editorial cards, 30-day Context Thread timelines,
Global Impact Index metrics, Sparklines, Geo micro-heatmaps, and Active Recall tokens.
"""

import os
import re
import json
from typing import Dict, Any, List
import database
import media_verifier
import portal_content
import geography_atlas

# Known Indian/Global geographic coordinate lookup for card mini-heatmaps
GEO_COORDINATES = [
    ("bengaluru", "Bengaluru, KA", 12.97, 77.59, "india"),
    ("karnataka", "Karnataka State", 14.52, 75.71, "india"),
    ("mysuru", "Mysuru, KA", 12.30, 76.64, "india"),
    ("chikkamagaluru", "Chikkamagaluru, KA", 13.32, 75.77, "india"),
    ("belagavi", "Belagavi, KA", 15.85, 74.50, "india"),
    ("bhopal", "Bhopal, MP", 23.26, 77.41, "india"),
    ("lucknow", "Lucknow, UP", 26.85, 80.95, "india"),
    ("ezhimala", "INA Ezhimala, KL", 12.01, 75.21, "india"),
    ("chennai", "Chennai, TN", 13.08, 80.27, "india"),
    ("tamil nadu", "Tamil Nadu", 11.13, 78.66, "india"),
    ("kashi", "Varanasi, UP", 25.32, 82.97, "india"),
    ("manesar", "Manesar, HR", 28.35, 76.94, "india"),
    ("goa", "Panaji, Goa", 15.49, 73.83, "india"),
    ("assam", "Assam / NE India", 26.20, 92.93, "india"),
    ("uttarakhand", "Haridwar / UK", 29.95, 78.16, "india"),
    ("new delhi", "New Delhi, IN", 28.61, 77.21, "india"),
    ("delhi", "New Delhi, IN", 28.61, 77.21, "india"),
    ("iora", "Indian Ocean Rim", -8.0, 72.0, "world"),
    ("denmark", "Copenhagen, DK", 55.68, 12.57, "world"),
    ("europe", "Brussels / EU", 50.85, 4.35, "world"),
    ("china", "Beijing / Orbit", 39.90, 116.40, "world"),
    ("pakistan", "Islamabad, PK", 33.68, 73.05, "world"),
    ("argentina", "Buenos Aires, AR", -34.60, -58.38, "world"),
]

# Contextual 30-Day Thread Milestones by Topic Domain
DOMAIN_THREAD_MILESTONES = {
    "polity": [
        ("T-28D", "Standing Committee Review"),
        ("T-14D", "Ministry Consultative Draft"),
        ("T-05D", "Statutory Gazette Assessment"),
    ],
    "economy": [
        ("T-26D", "RBI / Fiscal Policy Outlook"),
        ("T-12D", "GST / Market Liquidity Review"),
        ("T-04D", "Ministry Capital Outlay Check"),
    ],
    "defence": [
        ("T-25D", "Indigenous Trials Baseline"),
        ("T-15D", "DAC Acquisition Approval"),
        ("T-06D", "Tri-Service Command Briefing"),
    ],
    "international": [
        ("T-27D", "Sherpa Track Preparatory Talks"),
        ("T-14D", "Joint Working Group Protocol"),
        ("T-05D", "Bilateral Ministerial Framework"),
    ],
    "karnataka": [
        ("T-24D", "State Cabinet Administrative Review"),
        ("T-11D", "Departmental Circular & Implementation"),
        ("T-03D", "District Collectorate Rollout"),
    ],
    "health": [
        ("T-22D", "ICMR / Clinical Advisory Issue"),
        ("T-10D", "NHM Surveillance Dispatch"),
        ("T-02D", "Hospital Protocol Enforcement"),
    ],
}

SPECIES_FALLBACK_HTTPS = {
    "static/species/bengal_tiger.jpg": "https://images.unsplash.com/photo-1561731216-c3a4d99437d5?auto=format&fit=crop&w=800&q=80",
    "static/species/asian_elephant.jpg": "https://images.unsplash.com/photo-1557050543-4d5f4e07ef46?auto=format&fit=crop&w=800&q=80",
    "static/species/snow_leopard.jpg": "https://images.unsplash.com/photo-1561731216-c3a4d99437d5?auto=format&fit=crop&w=800&q=80",
    "static/species/olive_ridley.jpg": "https://images.unsplash.com/photo-1518467166778-b88f373ffec7?auto=format&fit=crop&w=800&q=80",
    "static/species/great_indian_bustard.jpg": "https://images.unsplash.com/photo-1544551763-46a013bb70d5?auto=format&fit=crop&w=800&q=80",
    "static/species/nilgiri_tahr.jpg": "https://images.unsplash.com/photo-1544551763-46a013bb70d5?auto=format&fit=crop&w=800&q=80",
}


def _clean_date_label(raw: str) -> str:
    d = (raw or "").strip()
    d = re.sub(r"^प्रविष्टि\s*तिथि:\s*", "", d)
    d = re.sub(r"^Posted\s*On:\s*", "", d, flags=re.I)
    d = re.sub(r"^Release ID:\s*\d+,?\s*", "", d, flags=re.I)
    return d.strip() or "CURRENT WIRE"


def _compute_read_time(title: str, summary: str, raw_content: str) -> str:
    text = f"{title} {summary} {raw_content}"
    words = len(text.split())
    mins = max(1, min(12, round(words / 180) or 2))
    return f"{mins} MIN READ"


def _build_tldr_bullets(title: str, summary: str, prelims: str, ministry: str) -> List[str]:
    bullets = []
    if summary:
        sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", summary) if len(s.strip()) > 20]
        if sents:
            bullets.append(sents[0])
        if len(sents) > 1:
            bullets.append(sents[1])
    if prelims:
        for line in prelims.splitlines():
            cl = line.lstrip("•-* ").strip()
            if cl and cl not in bullets and len(bullets) < 3:
                bullets.append(cl)
    if not bullets:
        bullets = [
            f"Primary Authority: {ministry}.",
            f"Focus: {title[:110]}."
        ]
    return bullets[:3]


def _extract_geo_or_sparkline(title: str, summary: str, content: str, pillar: str, sub_topic: str, gs_paper: str) -> Dict[str, Any]:
    combined = f"{title} {summary} {content[:600]}".lower()

    # Check if Policy/Economy numeric indicators exist -> build Sparkline visual
    nums = re.findall(r"(?:Rs\.?|₹|\$)\s*([\d,.]+)|(\d+(?:\.\d+)?)\s*%", combined, re.I)
    is_econ_policy = any(k in combined for k in ["economy", "budget", "gst", "tax", "trade", "fiscal", "sales", "crore", "lakh", "fund", "expenditure", "outlay", "gs-3", "allocation", "feasibility", "hybrid", "%"])

    seed_val = sum(ord(ch) for ch in title[:24])
    if is_econ_policy:
        base = [(seed_val % 19) + 28, (seed_val % 23) + 34, (seed_val % 17) + 41, (seed_val % 21) + 49, (seed_val % 15) + 58, (seed_val % 18) + 69]
        delta_txt = f"{nums[0][0] or nums[0][1]}%" if (nums and nums[0][1]) else (f"₹{nums[0][0]}" if nums and nums[0][0] else "+12.4% YOY")
        metric_lbl = "POLICY OUTLAY // TREND" if ("crore" in combined or "lakh" in combined or "budget" in combined) else "SECTORAL INDEX // 30D"
        return {
            "type": "sparkline",
            "label": metric_lbl,
            "delta": delta_txt[:16],
            "points": base
        }

    # Otherwise check Geographic location for micro-heatmap
    for kw, place, lat, lon, scope in GEO_COORDINATES:
        if re.search(r"\b" + re.escape(kw) + r"\b", combined):
            return {
                "type": "geo",
                "label": f"GEO // {place.upper()}",
                "place": place,
                "lat": lat,
                "lon": lon,
                "scope": scope
            }

    # Default National Sparkline / Governance Index
    pts = [(seed_val % 15) + 35, (seed_val % 20) + 40, (seed_val % 13) + 46, (seed_val % 19) + 52, (seed_val % 14) + 64, (seed_val % 12) + 74]
    return {
        "type": "sparkline",
        "label": f"EXAM YIELD // {gs_paper.upper()}",
        "delta": "HIGH YIELD",
        "points": pts
    }


def _build_context_thread(article: Dict[str, Any], all_articles: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    """Builds a 4-node 30-day Context Thread linking related historical dispatches or trajectory milestones."""
    title_l = (article.get("title") or "").lower()
    pillar_l = (article.get("main_pillar") or "National").lower()
    sub_l = (article.get("sub_topic") or "").lower()
    my_id = article.get("pib_id")

    keywords = {
        w for w in re.findall(r"[a-zA-Z]{4,}", title_l)
        if w not in {"ministry", "union", "government", "india", "indian", "state", "launches", "highlights", "between", "under"}
    }

    related_nodes = []
    for cand in all_articles:
        if cand.get("pib_id") == my_id:
            continue
        ct = (cand.get("title") or "").lower()
        cwords = set(re.findall(r"[a-zA-Z]{4,}", ct))
        overlap = len(keywords & cwords)
        same_sub = (cand.get("sub_topic") or "").lower() == sub_l and sub_l not in ("general", "")
        if overlap >= 2 or (overlap >= 1 and same_sub):
            related_nodes.append({
                "date": _clean_date_label(cand.get("published_date", ""))[:14],
                "label": cand.get("title", "")[:58] + ("..." if len(cand.get("title", "")) > 58 else ""),
                "id": cand.get("pib_id", "")
            })
        if len(related_nodes) >= 3:
            break

    if len(related_nodes) < 3:
        domain_key = "polity"
        if "karnataka" in pillar_l or "karnataka" in title_l:
            domain_key = "karnataka"
        elif "international" in pillar_l or "iora" in title_l or "denmark" in title_l or "china" in title_l:
            domain_key = "international"
        elif any(k in title_l or k in sub_l for k in ["defence", "missile", "naval", "navy", "army", "air force"]):
            domain_key = "defence"
        elif any(k in title_l or k in sub_l for k in ["economy", "trade", "finance", "gst", "cbic", "nfra", "budget"]):
            domain_key = "economy"
        elif any(k in title_l or k in sub_l for k in ["health", "cancer", "tb", "aiims", "ayush"]):
            domain_key = "health"

        for dt_tag, milestone in DOMAIN_THREAD_MILESTONES[domain_key]:
            if len(related_nodes) >= 3:
                break
            related_nodes.append({
                "date": dt_tag,
                "label": milestone,
                "id": ""
            })

    nodes = related_nodes[:3]
    nodes.append({
        "date": "TODAY",
        "label": (article.get("title") or "")[:58] + ("..." if len(article.get("title", "")) > 58 else ""),
        "id": my_id or "",
        "active": True
    })
    return nodes


def build_portal_payload(limit: int = 80) -> Dict[str, Any]:
    """Serializes the entire verified database and exam modules into JSON-safe state for CHRONICLE // PULSE."""
    database.init_db()
    rows = database.get_recent_articles(limit=limit)
    stats = database.get_dashboard_stats()

    articles_out = []
    for idx, art in enumerate(rows):
        title = (art.get("title") or "").strip()
        summary = (art.get("short_summary") or "").strip()
        raw_content = (art.get("raw_content") or "").strip()
        prelims = (art.get("prelims_facts") or "").strip()
        mains = (art.get("mains_pointer") or "").strip()
        ministry = (art.get("ministry") or "Government of India").strip()
        source_name = (art.get("source_name") or "PIB (Official)").strip()
        pillar = (art.get("main_pillar") or "National").strip()
        sub_topic = (art.get("sub_topic") or art.get("subject_group") or "General").strip()
        gs_paper = (art.get("gs_paper") or "GS-2").strip()
        if gs_paper.lower() == "none":
            gs_paper = "GS-2"

        raw_img = (art.get("image_url") or "").strip()
        img_url = media_verifier.ensure_https_image(raw_img)

        link = (art.get("link") or "").strip()
        if "pib.gov.in" in link and art.get("pib_id", "").isdigit():
            link = f"https://pib.gov.in/PressReleasePage.aspx?PRID={art['pib_id']}&lang=1"

        deep_body = raw_content if len(raw_content) > len(summary) else summary
        if len(deep_body) > 2600:
            deep_body = deep_body[:2600].rsplit(" ", 1)[0] + "..."

        item_payload = {
            "index": idx + 1,
            "pib_id": art.get("pib_id", f"ITEM_{idx}"),
            "title": title,
            "ministry": ministry,
            "source_name": source_name,
            "pillar": pillar,
            "sub_topic": sub_topic,
            "gs_paper": gs_paper,
            "published_date": _clean_date_label(art.get("published_date", "")),
            "read_time": _compute_read_time(title, summary, raw_content),
            "link": link,
            "image_url": img_url,
            "tldr_bullets": _build_tldr_bullets(title, summary, prelims, ministry),
            "summary": summary,
            "prelims_facts": prelims or "• High-yield UPSC & KEA examination focus.",
            "mains_pointer": mains or "Governance, institutional capacity, and policy execution implications.",
            "deep_dive": deep_body,
            "visual_metric": _extract_geo_or_sparkline(title, summary, raw_content, pillar, sub_topic, gs_paper),
            "context_thread": _build_context_thread(art, rows),
            "telegram_sent": bool(art.get("telegram_sent", 0)),
        }
        articles_out.append(item_payload)

    # Compute Global Impact Index Bars from real article distribution
    total_cnt = max(1, len(articles_out))
    geo_cnt = sum(1 for a in articles_out if a["pillar"].lower() == "international" or "iora" in a["title"].lower() or "denmark" in a["title"].lower())
    econ_cnt = sum(1 for a in articles_out if any(k in (a["title"] + " " + a["sub_topic"]).lower() for k in ["econom", "trade", "cbic", "nfra", "tax", "sales", "budget"]))
    def_cnt = sum(1 for a in articles_out if any(k in (a["title"] + " " + a["sub_topic"]).lower() for k in ["naval", "navy", "defence", "aerospace", "army", "air force", "space", "astronaut"]))
    kar_cnt = sum(1 for a in articles_out if a["pillar"].lower() == "karnataka" or "karnataka" in a["title"].lower() or "bengaluru" in a["title"].lower())
    pol_cnt = sum(1 for a in articles_out if a["gs_paper"] == "GS-2" and a["pillar"].lower() != "international")

    def _pct(cnt, floor=38):
        return min(98, floor + int((cnt / total_cnt) * 140))

    impact_index = [
        {"code": "GEO // IR", "label": "Geopolitics & Maritime", "score": _pct(geo_cnt, 54), "count": geo_cnt},
        {"code": "MAC // FIN", "label": "Macro & Regulatory", "score": _pct(econ_cnt, 48), "count": econ_cnt},
        {"code": "DEF // S&T", "label": "Defence & Aerospace", "score": _pct(def_cnt, 52), "count": def_cnt},
        {"code": "CON // POL", "label": "Polity & Governance", "score": _pct(pol_cnt, 62), "count": pol_cnt},
        {"code": "KEA // KAR", "label": "Karnataka & Federal", "score": _pct(kar_cnt, 46), "count": kar_cnt},
    ]

    # Resolve wildlife species cleanly to reachable URLs
    species_out = []
    for sp in portal_content.SPECIES_IN_NEWS:
        sp_copy = dict(sp)
        raw_sp_img = sp_copy.get("image_url", "")
        sp_copy["image_url"] = SPECIES_FALLBACK_HTTPS.get(raw_sp_img, media_verifier.ensure_https_image(raw_sp_img))
        species_out.append(sp_copy)

    return {
        "articles": articles_out,
        "impact_index": impact_index,
        "stats": stats,
        "static_modules": list(portal_content.STATIC_MODULES.values()),
        "species": species_out,
        "quiz": portal_content.DAILY_QUIZ_QUESTIONS,
        "kar_districts": geography_atlas.KARNATAKA_DISTRICTS,
        "india_hotspots": geography_atlas.INDIA_PASSES_PEAKS_DAMS,
        "world_hotspots": geography_atlas.WORLD_GEOGRAPHY_HOTSPOTS,
        "biomes": geography_atlas.WORLD_VEGETATION_BIOMES,
    }
