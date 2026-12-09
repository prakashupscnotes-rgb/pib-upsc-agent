"""
Interactive Google Maps Geographic Atlas & Live Current Affairs Locator for You to UPSC:
- Powered by Google Maps JavaScript API (Map Types: Roadmap, Satellite, Hybrid, Terrain)
- Automatically locates Live Current Affairs Places in News across World, Nation (India), and Karnataka
- Directional river flowlines, Mega Dams, 31 Karnataka Districts, India Passes/Parks & World Straits
- Mobile-first responsive map toolbar, quick-zoom presets (World / India / Karnataka), & live search
"""

import re
import json
from typing import Dict, List, Any, Optional
import config
import database
import media_verifier
import geography_atlas
import portal_content
import thematic_assets

_EXTRA_MAP_HTTPS = {
    "static/species/bengal_tiger.jpg": "https://images.unsplash.com/photo-1561731216-c3a4d99437d5?auto=format&fit=crop&w=800&q=80",
    "static/species/olive_ridley.jpg": "https://images.unsplash.com/photo-1518467166778-b88f373ffec7?auto=format&fit=crop&w=800&q=80",
}

# Gazetteer mapping geographic names & institutional landmarks in live articles to coordinates
_LIVE_PLACE_GAZETTEER: List[Dict[str, Any]] = [
    # --- NATION (INDIA) STATES, CITIES, STRATEGIC SITES ---
    {"name": "New Delhi (National Capital)", "scope": "Nation", "lat": 28.6139, "lon": 77.2090,
     "patterns": ["new delhi", "bharat mandapam", "lok sabha", "rajya sabha", "supreme court", "vigyan bhawan", "kartavya path", "jakhira", "aiims delhi"]},
    {"name": "Varanasi (Kashi), Uttar Pradesh", "scope": "Nation", "lat": 25.3176, "lon": 82.9739,
     "patterns": ["varanasi", "kashi", "kashi tamil sangam"]},
    {"name": "Prayagraj, Uttar Pradesh", "scope": "Nation", "lat": 25.4358, "lon": 81.8463,
     "patterns": ["prayagraj", "triveni sangam", "maha kumbh"]},
    {"name": "Ayodhya, Uttar Pradesh", "scope": "Nation", "lat": 26.7922, "lon": 82.1998,
     "patterns": ["ayodhya"]},
    {"name": "Haridwar, Uttarakhand", "scope": "Nation", "lat": 29.9457, "lon": 78.1642,
     "patterns": ["haridwar", "rishikesh", "uttarakhand"]},
    {"name": "Patna, Bihar", "scope": "Nation", "lat": 25.5941, "lon": 85.1376,
     "patterns": ["patna", "vaishali", "nalanda", "bihar"]},
    {"name": "Chennai, Tamil Nadu", "scope": "Nation", "lat": 13.0827, "lon": 80.2707,
     "patterns": ["chennai", "tamil nadu", "kalpakkam", "tuticorin", "thoothukudi", "dmk"]},
    {"name": "Mumbai, Maharashtra", "scope": "Nation", "lat": 19.0760, "lon": 72.8777,
     "patterns": ["mumbai", "maharashtra", "bhandara", "nagpur", "pune", "rbi headquarters", "sebi"]},
    {"name": "Hyderabad, Telangana", "scope": "Nation", "lat": 17.3850, "lon": 78.4867,
     "patterns": ["hyderabad", "telangana", "amberpet", "secunderabad"]},
    {"name": "Manesar & Gurugram, Haryana", "scope": "Nation", "lat": 28.3547, "lon": 76.9378,
     "patterns": ["manesar", "gurugram", "haryana", "iica campus"]},
    {"name": "Ahmedabad & GIFT City, Gujarat", "scope": "Nation", "lat": 23.0225, "lon": 72.5714,
     "patterns": ["ahmedabad", "gift city", "gandhinagar", "gujarat", "kutch", "rann of kutch", "dholera", "surat"]},
    {"name": "Kolkata & Sundarbans, West Bengal", "scope": "Nation", "lat": 22.5726, "lon": 88.3639,
     "patterns": ["kolkata", "west bengal", "sundarbans", "haldia"]},
    {"name": "Bhubaneswar & Chandipur, Odisha", "scope": "Nation", "lat": 20.2961, "lon": 85.8245,
     "patterns": ["odisha", "bhubaneswar", "chandipur", "balasore", "abdul kalam island", "wheeler island", "chilika", "similipal"]},
    {"name": "Sriharikota (ISRO SDSC), Andhra Pradesh", "scope": "Nation", "lat": 13.7199, "lon": 80.2304,
     "patterns": ["sriharikota", "satish dhawan", "visakhapatnam", "amaravati", "andhra pradesh", "tirupati"]},
    {"name": "Kochi & Thiruvananthapuram, Kerala", "scope": "Nation", "lat": 9.9312, "lon": 76.2673,
     "patterns": ["kochi", "cochin", "thiruvananthapuram", "vizhinjam", "kerala", "wayanad", "ezhimala"]},
    {"name": "Srinagar & LoC Sector, Jammu & Kashmir", "scope": "Nation", "lat": 34.0837, "lon": 74.7973,
     "patterns": ["srinagar", "jammu & kashmir", "jammu and kashmir", "pahalgam", "kupwara", "loc", "line of control"]},
    {"name": "Leh & Siachen Sector, Ladakh", "scope": "Nation", "lat": 34.1526, "lon": 77.5771,
     "patterns": ["ladakh", "leh", "galwan", "siachen", "pangong", "demchok", "depsang", "hanle"]},
    {"name": "Guwahati & Kaziranga, Assam", "scope": "Nation", "lat": 26.1445, "lon": 91.7362,
     "patterns": ["assam", "guwahati", "kaziranga", "brahmaputra", "northeast"]},
    {"name": "Imphal & Loktak, Manipur", "scope": "Nation", "lat": 24.8170, "lon": 93.9368,
     "patterns": ["manipur", "imphal", "loktak"]},
    {"name": "Itanagar & Tawang, Arunachal Pradesh", "scope": "Nation", "lat": 27.5860, "lon": 91.8594,
     "patterns": ["arunachal", "tawang", "sela tunnel"]},
    {"name": "Panaji, Goa", "scope": "Nation", "lat": 15.4909, "lon": 73.8278,
     "patterns": ["goa", "panaji", "mormugao"]},
    {"name": "Chandigarh & Punjab", "scope": "Nation", "lat": 30.7333, "lon": 76.7794,
     "patterns": ["punjab", "chandigarh", "amritsar", "attari"]},
    {"name": "Jaipur & Pokhran, Rajasthan", "scope": "Nation", "lat": 26.9124, "lon": 75.7873,
     "patterns": ["rajasthan", "jaipur", "pokhran", "jaisalmer"]},
    {"name": "Bhopal & Kuno, Madhya Pradesh", "scope": "Nation", "lat": 23.2599, "lon": 77.4126,
     "patterns": ["madhya pradesh", "bhopal", "indore", "kuno", "ujjain"]},
    {"name": "Andaman & Nicobar Islands (Campbell Bay)", "scope": "Nation", "lat": 11.6234, "lon": 92.7265,
     "patterns": ["andaman", "nicobar", "port blair", "great nicobar", "campbell bay"]},
    {"name": "Lakshadweep Archipelago", "scope": "Nation", "lat": 10.5667, "lon": 72.6417,
     "patterns": ["lakshadweep", "minicoy", "agatti", "kavaratti"]},
    # --- KARNATAKA CITIES & DISTRICTS ---
    {"name": "Bengaluru, Karnataka", "scope": "Karnataka", "lat": 12.9716, "lon": 77.5946,
     "patterns": ["bengaluru", "bangalore", "vidhana soudha", "nimhans", "hebbal", "kempegowda"]},
    {"name": "Hubballi-Dharwad, Karnataka", "scope": "Karnataka", "lat": 15.3647, "lon": 75.1240,
     "patterns": ["hubballi", "dharwad"]},
    {"name": "Belagavi, Karnataka", "scope": "Karnataka", "lat": 15.8497, "lon": 74.4977,
     "patterns": ["belagavi", "belgaum", "suvarna vidhana soudha", "mes leaders"]},
    {"name": "Mandya, Karnataka", "scope": "Karnataka", "lat": 12.5218, "lon": 76.8951,
     "patterns": ["mandya"]},
    {"name": "Mysuru, Karnataka", "scope": "Karnataka", "lat": 12.2958, "lon": 76.6394,
     "patterns": ["mysuru", "mysore"]},
    {"name": "Mangaluru (Dakshina Kannada)", "scope": "Karnataka", "lat": 12.9141, "lon": 74.8560,
     "patterns": ["mangaluru", "mangalore", "dakshina kannada"]},
    {"name": "Karwar (Uttara Kannada)", "scope": "Karnataka", "lat": 14.8185, "lon": 74.1303,
     "patterns": ["karwar", "ins kadamba", "project seabird", "uttara kannada"]},
    {"name": "Kalaburagi (Kalyana Karnataka)", "scope": "Karnataka", "lat": 17.3297, "lon": 76.8343,
     "patterns": ["kalaburagi", "kkrdb", "kalyana karnataka"]},
    {"name": "Hampi & Vijayanagara, Karnataka", "scope": "Karnataka", "lat": 15.3350, "lon": 76.4600,
     "patterns": ["vijayanagara", "hosapete", "hampi", "tungabhadra"]},
    # --- WORLD STRATEGIC COUNTRIES, SUMMIT CITIES, INSTITUTIONS & MARITIME CORRIDORS ---
    {"name": "United Nations HQ (New York), USA", "scope": "World", "lat": 40.7489, "lon": -73.9680,
     "patterns": ["united nations", "un ", "unga", "unsc", "new york"]},
    {"name": "Washington D.C., United States", "scope": "World", "lat": 38.9072, "lon": -77.0369,
     "patterns": ["united states", "u.s.", "washington", "pentagon", "white house", "usa", "america"]},
    {"name": "Geneva (WHO / WTO / UNAIDS), Switzerland", "scope": "World", "lat": 46.2044, "lon": 6.1432,
     "patterns": ["geneva", "who", "wto", "unaids", "unhrc", "davos", "switzerland", "wef"]},
    {"name": "London, United Kingdom", "scope": "World", "lat": 51.5074, "lon": -0.1278,
     "patterns": ["united kingdom", "britain", "uk", "london"]},
    {"name": "Paris, France", "scope": "World", "lat": 48.8566, "lon": 2.3522,
     "patterns": ["france", "paris", "unesco", "fatf", "rafale"]},
    {"name": "Brussels (EU & NATO), Belgium", "scope": "World", "lat": 50.8503, "lon": 4.3517,
     "patterns": ["european union", "brussels", "nato", "belgium"]},
    {"name": "Berlin, Germany", "scope": "World", "lat": 52.5200, "lon": 13.4050,
     "patterns": ["germany", "berlin"]},
    {"name": "Rome (FAO), Italy", "scope": "World", "lat": 41.9028, "lon": 12.4964,
     "patterns": ["italy", "rome", "g7"]},
    {"name": "Moscow, Russia", "scope": "World", "lat": 55.7558, "lon": 37.6173,
     "patterns": ["russia", "moscow", "kremlin"]},
    {"name": "Kyiv, Ukraine", "scope": "World", "lat": 50.4501, "lon": 30.5234,
     "patterns": ["ukraine", "kyiv"]},
    {"name": "Beijing, China", "scope": "World", "lat": 39.9042, "lon": 116.4074,
     "patterns": ["china", "beijing", "lac", "taiwan"]},
    {"name": "Tokyo, Japan", "scope": "World", "lat": 35.6762, "lon": 139.6503,
     "patterns": ["japan", "tokyo", "quad"]},
    {"name": "Seoul, South Korea", "scope": "World", "lat": 37.5665, "lon": 126.9780,
     "patterns": ["south korea", "seoul"]},
    {"name": "Singapore (Strait of Malacca)", "scope": "World", "lat": 1.3521, "lon": 103.8198,
     "patterns": ["singapore", "asean", "malacca", "undersea cable"]},
    {"name": "Abu Dhabi & Dubai, UAE", "scope": "World", "lat": 24.4539, "lon": 54.3773,
     "patterns": ["uae", "abu dhabi", "dubai", "imec"]},
    {"name": "Riyadh, Saudi Arabia", "scope": "World", "lat": 24.7136, "lon": 46.6753,
     "patterns": ["saudi arabia", "riyadh"]},
    {"name": "Doha, Qatar", "scope": "World", "lat": 25.2854, "lon": 51.5310,
     "patterns": ["qatar", "doha"]},
    {"name": "Tehran & Chabahar Corridor, Iran", "scope": "World", "lat": 35.6892, "lon": 51.3890,
     "patterns": ["iran", "tehran", "chabahar", "hormuz"]},
    {"name": "Jerusalem & West Asia", "scope": "World", "lat": 31.7683, "lon": 35.2137,
     "patterns": ["israel", "gaza", "palestine", "jerusalem", "tel aviv", "west asia"]},
    {"name": "Red Sea & Bab-el-Mandeb Corridor", "scope": "World", "lat": 12.5833, "lon": 43.3333,
     "patterns": ["red sea", "bab-el-mandeb", "yemen", "suez canal", "djibouti"]},
    {"name": "Islamabad / Border Watch, Pakistan", "scope": "World", "lat": 33.6844, "lon": 73.0479,
     "patterns": ["pakistan", "islamabad", "karachi"]},
    {"name": "Dhaka, Bangladesh", "scope": "World", "lat": 23.8103, "lon": 90.4125,
     "patterns": ["bangladesh", "dhaka", "bimstec"]},
    {"name": "Colombo, Sri Lanka", "scope": "World", "lat": 6.9271, "lon": 79.8612,
     "patterns": ["sri lanka", "colombo", "trincomalee", "katchatheevu"]},
    {"name": "Male, Maldives", "scope": "World", "lat": 4.1755, "lon": 73.5093,
     "patterns": ["maldives", "male"]},
    {"name": "Kathmandu, Nepal", "scope": "World", "lat": 27.7172, "lon": 85.3240,
     "patterns": ["nepal", "kathmandu", "kalapani"]},
    {"name": "Thimphu, Bhutan", "scope": "World", "lat": 27.4728, "lon": 89.6393,
     "patterns": ["bhutan", "thimphu", "doklam"]},
    {"name": "Naypyidaw, Myanmar", "scope": "World", "lat": 19.7633, "lon": 96.0785,
     "patterns": ["myanmar", "kaladan", "sittwe"]},
    {"name": "Canberra, Australia", "scope": "World", "lat": -35.2809, "lon": 149.1300,
     "patterns": ["australia", "canberra", "sydney", "melbourne"]},
    {"name": "Ottawa, Canada", "scope": "World", "lat": 45.4215, "lon": -75.6972,
     "patterns": ["canada", "ottawa"]},
    {"name": "Brasilia & Belem (COP), Brazil", "scope": "World", "lat": -15.7975, "lon": -47.8919,
     "patterns": ["brazil", "brics", "belem", "cop30", "amazon"]},
    {"name": "Johannesburg, South Africa", "scope": "World", "lat": -26.2041, "lon": 28.0473,
     "patterns": ["south africa", "johannesburg", "g20", "africa", "african union"]},
    {"name": "Nairobi (UNEP), Kenya", "scope": "World", "lat": -1.2921, "lon": 36.8219,
     "patterns": ["kenya", "nairobi", "unep"]},
    {"name": "Mauritius (Indian Ocean / IORA)", "scope": "World", "lat": -20.3484, "lon": 57.5522,
     "patterns": ["mauritius", "iora", "chagos", "diego garcia"]},
    {"name": "South China Sea & Indo-Pacific", "scope": "World", "lat": 12.0000, "lon": 114.0000,
     "patterns": ["south china sea", "indo-pacific", "philippines", "manila", "vietnam"]},
]

# Precompile strict word-boundary matchers once per import
for _g in _LIVE_PLACE_GAZETTEER:
    _g["_regexes"] = [re.compile(r"\b" + re.escape(p.strip()) + r"\b", re.I) for p in _g["patterns"]]


def _resolve_map_img(path: str) -> str:
    if not path:
        return media_verifier.ensure_https_image("")
    if path in _EXTRA_MAP_HTTPS:
        return _EXTRA_MAP_HTTPS[path]
    if path.startswith("http"):
        return path
    return media_verifier.LOCAL_TO_CDN_MAP.get(path, media_verifier.ensure_https_image(path))


def extract_live_places_in_news(limit: int = 120) -> List[Dict[str, Any]]:
    """
    Scans recent relevant articles in SQLite and groups matched news items onto
    exact World, Nation (India), and Karnataka geographic pins for Google Maps.
    """
    articles = database.get_recent_articles(limit=limit)
    grouped: Dict[str, Dict[str, Any]] = {}

    for art in articles:
        title = (art.get("title") or "").strip()
        summary = (art.get("short_summary") or "").strip()
        ministry = (art.get("ministry") or "").strip()
        raw_snippet = (art.get("raw_content") or "")[:900]
        blob = f"{title} {summary} {ministry} {raw_snippet}"

        matched_for_article = 0
        for g in _LIVE_PLACE_GAZETTEER:
            # Skip generic New Delhi noise unless specifically matched in title/summary
            target_text = f"{title} {summary}" if "New Delhi" in g["name"] else blob
            if any(rx.search(target_text) for rx in g["_regexes"]):
                key = g["name"]
                if key not in grouped:
                    img = _resolve_map_img(art.get("image_url") or "")
                    grouped[key] = {
                        "name": g["name"],
                        "scope": g["scope"],
                        "lat": g["lat"],
                        "lon": g["lon"],
                        "image": img,
                        "items": [],
                    }
                if len(grouped[key]["items"]) < 4:
                    # Prefer article-level photo if first slot didn't have custom photo
                    art_img = _resolve_map_img(art.get("image_url") or "")
                    if not grouped[key]["items"] and art_img:
                        grouped[key]["image"] = art_img
                    raw_art_link = (art.get("link") or "").strip()
                    art_pid = str(art.get("pib_id") or "")
                    if ("pib.gov.in" in raw_art_link.lower() or art_pid.isdigit()) and art_pid.isdigit():
                        clean_art_link = f"https://pib.gov.in/PressReleasePage.aspx?PRID={art_pid}&lang=1"
                    elif raw_art_link.startswith("http"):
                        clean_art_link = raw_art_link
                    else:
                        clean_art_link = ""
                    clean_map_sum = re.sub(r"Today's Cache[^\n.]*\.?", "", summary, flags=re.I).strip()
                    grouped[key]["items"].append({
                        "title": title,
                        "source": art.get("source_name") or "PIB (Official)",
                        "gs": art.get("gs_paper") or "GS-2",
                        "date": (art.get("published_date") or "")[:30],
                        "summary": clean_map_sum[:210] + ("..." if len(clean_map_sum) > 210 else ""),
                        "link": clean_art_link,
                    })
                matched_for_article += 1
                if matched_for_article >= 3:
                    break

    # Include curated UPSC static Places in News if not already represented by live pins
    for sp in portal_content.PLACES_IN_NEWS:
        if sp["name"] not in grouped:
            is_india = "India" in sp["region"] or "Karnataka" in sp["region"] or "Kerala" in sp["region"] or "Bihar" in sp["region"] or "Uttar Pradesh" in sp["region"]
            scope = "Karnataka" if "Karnataka" in sp["region"] else ("Nation" if is_india else "World")
            grouped[sp["name"]] = {
                "name": sp["name"],
                "scope": scope,
                "lat": sp["lat"],
                "lon": sp["lon"],
                "image": _resolve_map_img("static/images/international_summit.jpg" if scope == "World" else "static/images/parliament_polity.jpg"),
                "items": [{
                    "title": f"{sp['region']} — Key Exam Hotspot",
                    "source": "UPSC Geo-Brief",
                    "gs": "GS-1 / Prelims",
                    "date": "Current Affairs Core",
                    "summary": f"{sp['importance']} {sp['upsc_kea_facts']}",
                    "link": "",
                }],
            }

    return list(grouped.values())


def get_map_data() -> Dict[str, Any]:
    """Returns rivers, dams, 31-district datasets, World/India hotspots, and live news geo-pins."""
    rivers_data = [
        {
            "id": rv["id"],
            "name": rv["name"],
            "region": rv["region"],
            "flow_direction": rv["flow_direction"],
            "drainage": rv["drainage"],
            "length_km": rv["length_km"],
            "origin": rv["origin"],
            "mouth": rv["mouth"],
            "tributaries": rv["tributaries"],
            "flow_dir": f"{rv['origin']} -> {rv['mouth']}",
            "color": rv["color"],
            "weight": rv["weight"],
            "coords": rv["coords"],
            "dams": [rv["dams"]],
            "speciality": rv["speciality"].replace("**", ""),
            "pyq_tag": rv["pyq_tag"],
            "facts": rv["speciality"].replace("**", ""),
        }
        for rv in geography_atlas.RIVERS_EAST_WEST_CATALOG
    ]

    dams_data = [
        {
            "name": dm["name"],
            "river": dm["river"],
            "district": dm["district"],
            "lat": dm["lat"],
            "lon": dm["lon"],
            "capacity": dm.get("capacity", "Major Reservoir"),
            "engineer": dm.get("engineer", "State Water Resources"),
            "image": _resolve_map_img(dm.get("image", "static/images/dam_cauvery_krs.jpg")),
            "news": dm["facts"],
        }
        for dm in geography_atlas.KARNATAKA_RIVERS_DAMS
    ]

    districts_data = [
        {
            "name": dt["name"],
            "hq": dt["hq"],
            "lat": dt["lat"],
            "lon": dt["lon"],
            "div": dt["division"],
            "img": _resolve_map_img(dt.get("img", "static/images/karnataka_vidhana.jpg")),
            "news": dt["facts"],
        }
        for dt in geography_atlas.KARNATAKA_DISTRICTS
    ]

    india_hotspots = [
        {"name": p["name"], "category": p["category"], "lat": p["lat"], "lon": p["lon"], "facts": p["facts"]}
        for p in geography_atlas.INDIA_PASSES_PEAKS_DAMS
    ] + [
        {"name": pk["name"], "category": pk["type"], "lat": pk["lat"], "lon": pk["lon"], "facts": pk["facts"]}
        for pk in geography_atlas.KARNATAKA_NATIONAL_PARKS
    ]

    world_hotspots = [
        {"name": w["name"], "category": w["category"], "lat": w["lat"], "lon": w["lon"], "facts": w["facts"]}
        for w in geography_atlas.WORLD_GEOGRAPHY_HOTSPOTS
    ]

    live_news_places = extract_live_places_in_news(limit=120)

    ramsar_sites = []
    for rs in geography_atlas.INDIA_RAMSAR_SITES:
        rs_copy = dict(rs)
        rs_copy["hd_animal_image"] = media_verifier.fetch_wikipedia_hd_original(rs["animal_wiki"])
        ramsar_sites.append(rs_copy)

    ka_protected = [
        {"name": pk["name"], "type": pk["type"], "district": "Karnataka Reserve", "lat": pk["lat"], "lon": pk["lon"], "facts": pk["facts"]}
        for pk in geography_atlas.KARNATAKA_NATIONAL_PARKS
    ] + [
        {"name": kw["name"], "type": kw["type"], "district": kw["district"], "lat": kw["lat"], "lon": kw["lon"], "facts": kw["facts"]}
        for kw in geography_atlas.KARNATAKA_PROTECTED_WETLANDS
    ]

    return {
        "rivers": rivers_data,
        "dams": dams_data,
        "districts": districts_data,
        "india_hotspots": india_hotspots,
        "world_hotspots": world_hotspots,
        "live_news_places": live_news_places,
        "ramsar_sites": ramsar_sites,
        "ka_protected": ka_protected,
    }


def _safe_json_for_html(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def get_interactive_map_html(
    saved_vault_ids: Optional[set] = None,
    map_data_override: Optional[Dict[str, Any]] = None,
) -> str:
    data = map_data_override if map_data_override is not None else get_map_data()
    api_key = config._get_secret("GOOGLE_MAPS_API_KEY", "") or config.GOOGLE_MAPS_API_KEY
    pre_saved = sorted(str(x).replace("ramsar_", "") for x in (saved_vault_ids or set()) if str(x).startswith("ramsar_"))
    pre_saved_json = _safe_json_for_html(pre_saved)
    maps_script_tag = (
        f'<script async defer src="https://maps.googleapis.com/maps/api/js?key={api_key}&callback=initYouToUpscMap"></script>'
        if api_key
        else '<script>window.addEventListener("DOMContentLoaded",function(){if(typeof initLeafletFallback==="function"){initLeafletFallback();}});</script>'
    )
    engine_label = "Google Maps API · Click any river line or Ramsar pin for UPSC/KEA details" if api_key else "OpenStreetMap / CARTO Atlas (Add GOOGLE_MAPS_API_KEY for Google Terrain/Satellite)"

    rivers_json = _safe_json_for_html(data["rivers"])
    dams_json = _safe_json_for_html(data["dams"])
    districts_json = _safe_json_for_html(data["districts"])
    india_json = _safe_json_for_html(data["india_hotspots"])
    world_json = _safe_json_for_html(data["world_hotspots"])
    live_json = _safe_json_for_html(data["live_news_places"])
    ramsar_json = _safe_json_for_html(data["ramsar_sites"])
    ka_prot_json = _safe_json_for_html(data["ka_protected"])

    live_count = len(data["live_news_places"])
    world_live_cnt = sum(1 for x in data["live_news_places"] if x["scope"] == "World")
    nation_live_cnt = sum(1 for x in data["live_news_places"] if x["scope"] in ("Nation", "Karnataka"))
    ramsar_cnt = len(data["ramsar_sites"])
    ka_prot_cnt = len(data["ka_protected"])
    east_riv_cnt = sum(1 for r in data["rivers"] if r.get("flow_direction") == "East-Flowing")
    west_riv_cnt = sum(1 for r in data["rivers"] if r.get("flow_direction") == "West-Flowing")

    pin_cur_uri = thematic_assets._svg_data_uri(thematic_assets._CURSOR_SVGS["maps_def"][0])
    mag_cur_uri = thematic_assets._svg_data_uri(thematic_assets._CURSOR_SVGS["maps_ptr"][0])

    html_code = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0" />
    <title>You to UPSC | Google Maps Current Affairs Atlas</title>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <style>
        * {{ box-sizing: border-box; }}
        html, body {{
            margin: 0;
            padding: 0;
            width: 100%;
            height: 100%;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: #f8fafc;
            cursor: url("{pin_cur_uri}") 14 24, auto;
            overflow: hidden;
        }}
        button, select, input, a {{
            cursor: url("{mag_cur_uri}") 12 12, pointer;
        }}
        @keyframes mapPingBurst {{
            0% {{ transform: translate(-50%, -50%) scale(0.25); opacity: 0.95; }}
            100% {{ transform: translate(-50%, -50%) scale(2.7); opacity: 0; }}
        }}
        .map-ping-fx {{
            position: fixed;
            width: 28px;
            height: 28px;
            border-radius: 50%;
            border: 2.5px solid #ef4444;
            box-shadow: 0 0 0 5px rgba(13, 148, 136, 0.25);
            pointer-events: none;
            z-index: 9999;
            animation: mapPingBurst 0.6s ease-out forwards;
        }}
        .map-shell {{
            display: flex;
            flex-direction: column;
            width: 100%;
            height: 100%;
            border-radius: 14px;
            overflow: hidden;
            border: 1px solid #cbd5e1;
            background: #ffffff;
            box-shadow: 0 4px 18px rgba(15,23,42,0.10);
        }}
        .map-toolbar {{
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 8px;
            padding: 10px 12px;
            background: #0f172a;
            color: #f8fafc;
            border-bottom: 3px solid #f59e0b;
        }}
        .toolbar-group {{
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 6px;
        }}
        .scope-btn {{
            background: #1e293b;
            color: #e2e8f0;
            border: 1px solid #334155;
            border-radius: 999px;
            padding: 6px 11px;
            font-size: 12px;
            font-weight: 700;
            cursor: pointer;
            white-space: nowrap;
            transition: all 0.15s ease;
        }}
        .scope-btn.active {{
            background: #f59e0b;
            color: #0f172a;
            border-color: #fbbf24;
        }}
        .scope-btn.live.active {{
            background: #ef4444;
            color: #ffffff;
            border-color: #f87171;
        }}
        .search-wrap {{
            display: flex;
            align-items: center;
            gap: 6px;
            flex: 1 1 210px;
            max-width: 340px;
        }}
        .search-input {{
            width: 100%;
            padding: 6px 10px;
            border-radius: 999px;
            border: 1px solid #475569;
            background: #1e293b;
            color: #ffffff;
            font-size: 12.5px;
            outline: none;
        }}
        .search-input::placeholder {{ color: #94a3b8; }}
        .preset-select {{
            background: #1e293b;
            color: #f8fafc;
            border: 1px solid #475569;
            border-radius: 999px;
            padding: 6px 10px;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
        }}
        #gmap {{
            flex: 1 1 auto;
            width: 100%;
            min-height: 430px;
        }}
        .legend-bar {{
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            padding: 7px 12px;
            background: #ffffff;
            border-top: 1px solid #e2e8f0;
            font-size: 11.5px;
            color: #334155;
            align-items: center;
            justify-content: space-between;
        }}
        .legend-dots {{
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            align-items: center;
        }}
        .dot-item {{
            display: inline-flex;
            align-items: center;
            gap: 5px;
            font-weight: 600;
        }}
        .dot {{
            width: 10px;
            height: 10px;
            border-radius: 50%;
            display: inline-block;
            border: 1.5px solid #0f172a;
        }}
        .iw-card {{
            max-width: min(300px, calc(100vw - 72px));
            font-family: inherit;
            color: #0f172a;
        }}
        .iw-card img {{
            width: 100%;
            height: 150px;
            object-fit: contain;
            background: #0f172a;
            border-radius: 8px;
            margin-bottom: 7px;
        }}
        .iw-title {{
            font-size: 14px;
            font-weight: 800;
            margin: 0 0 5px 0;
            color: #0f172a;
        }}
        .iw-badge {{
            display: inline-block;
            padding: 2px 8px;
            border-radius: 999px;
            font-size: 11px;
            font-weight: 700;
            margin: 0 4px 5px 0;
        }}
        .iw-item {{
            background: #f8fafc;
            border-left: 3px solid #ef4444;
            padding: 6px 8px;
            border-radius: 5px;
            margin-top: 6px;
            font-size: 12px;
            line-height: 1.4;
        }}
        .iw-item a {{
            color: #1d4ed8;
            font-weight: 700;
            text-decoration: none;
        }}
        #map-error-banner {{
            display: none;
            padding: 12px 16px;
            background: #fef2f2;
            color: #991b1b;
            border-bottom: 1px solid #fecaca;
            font-size: 12.5px;
            font-weight: 600;
        }}
        @media (max-width: 640px) {{
            .map-toolbar {{ padding: 8px; gap: 6px; }}
            .scope-btn {{ padding: 5px 9px; font-size: 11px; }}
            .search-wrap {{ max-width: 100%; flex: 1 1 100%; }}
            .legend-bar {{ font-size: 10.5px; padding: 6px 8px; }}
        }}
    </style>
</head>
<body>
    <div class="map-shell">
        <div id="map-error-banner">
            Google Maps reported an API/referrer authorization notice. Check Google Cloud console allowed HTTP referrers or billing status for this key.
        </div>
        <div class="map-toolbar">
            <div class="toolbar-group">
                <button class="scope-btn live active" id="btn-live" onclick="toggleGroup('live')">
                    🔴 News Places ({live_count})
                </button>
                <button class="scope-btn active" id="btn-ramsar" style="border-color:#14b8a6;" onclick="toggleGroup('ramsar')">
                    🦩 Ramsar Sites ({ramsar_cnt})
                </button>
                <button class="scope-btn active" id="btn-world" onclick="toggleGroup('world')">
                    🌍 World ({world_live_cnt}+)
                </button>
                <button class="scope-btn active" id="btn-nation" onclick="toggleGroup('nation')">
                    🇮🇳 India ({nation_live_cnt}+)
                </button>
                <button class="scope-btn active" id="btn-kar" onclick="toggleGroup('kar')">
                    🟡 KA Districts & Dams
                </button>
                <button class="scope-btn active" id="btn-east" style="border-color:#2563eb;" onclick="toggleGroup('east')">
                    ➡️ East Rivers ({east_riv_cnt})
                </button>
                <button class="scope-btn active" id="btn-west" style="border-color:#10b981;" onclick="toggleGroup('west')">
                    ⬅️ West Rivers ({west_riv_cnt})
                </button>
                <button class="scope-btn active" id="btn-kaprot" style="border-color:#10b981;" onclick="toggleGroup('kaprot')">
                    🌳 KA Protected & Wetlands ({ka_prot_cnt})
                </button>
            </div>
            <div class="search-wrap">
                <input type="text" id="placeSearch" class="search-input" placeholder="Search river, city, dam, Ramsar site or animal..." onkeyup="filterAndJump(event)" />
                <select id="viewPreset" class="preset-select" onchange="jumpViewport(this.value)">
                    <option value="india">🇮🇳 Focus: India & World</option>
                    <option value="karnataka">🟡 Focus: Karnataka Rivers & Protected</option>
                    <option value="ramsar">🦩 India Ramsar Wetlands</option>
                    <option value="world">🌍 Full World View</option>
                </select>
            </div>
        </div>
        <div id="gmap"></div>
        <div class="legend-bar">
            <div class="legend-dots">
                <span class="dot-item"><span class="dot" style="background:#ef4444;"></span>Live Current Affairs</span>
                <span class="dot-item"><span class="dot" style="background:#2563eb;"></span>East-Flowing Rivers (Delta)</span>
                <span class="dot-item"><span class="dot" style="background:#10b981;"></span>West-Flowing Rivers (Estuary)</span>
                <span class="dot-item"><span class="dot" style="background:#0d9488;"></span>India Ramsar Wetlands</span>
                <span class="dot-item"><span class="dot" style="background:#16a34a;"></span>KA Protected</span>
                <span class="dot-item"><span class="dot" style="background:#f59e0b;"></span>31 Districts</span>
            </div>
            <div><b id="map-engine-label">{engine_label}</b></div>
        </div>
    </div>

    <script>
        var riversData = {rivers_json};
        var damsData = {dams_json};
        var districtsData = {districts_json};
        var indiaData = {india_json};
        var worldData = {world_json};
        var livePlacesData = {live_json};
        var ramsarData = {ramsar_json};
        var kaProtData = {ka_prot_json};

        var map = null;
        var leafletMap = null;
        var leafletLayers = null;
        var usingLeaflet = false;
        var activeInfoWindow = null;
        var groups = {{
            live: [],
            ramsar: [],
            world: [],
            nation: [],
            kar: [],
            east: [],
            west: [],
            kaprot: []
        }};
        var groupVisible = {{
            live: true,
            ramsar: true,
            world: true,
            nation: true,
            kar: true,
            east: true,
            west: true,
            kaprot: true
        }};
        var searchablePins = [];

        function escHtml(str) {{
            if (!str) return "";
            return String(str)
                .replace(/&/g, "&amp;")
                .replace(/</g, "&lt;")
                .replace(/>/g, "&gt;")
                .replace(/"/g, "&quot;")
                .replace(/'/g, "&#39;");
        }}

        function makeDotIcon(color, scale) {{
            return {{
                path: google.maps.SymbolPath.CIRCLE,
                fillColor: color,
                fillOpacity: 0.94,
                strokeColor: "#ffffff",
                strokeWeight: 2,
                scale: scale || 8
            }};
        }}

        function openIW(marker, html) {{
            if (!activeInfoWindow) {{
                activeInfoWindow = new google.maps.InfoWindow();
            }}
            activeInfoWindow.setContent(html);
            activeInfoWindow.open({{ anchor: marker, map: map }});
        }}

        window.gm_authFailure = function() {{
            if (typeof initLeafletFallback === "function") {{
                initLeafletFallback("Google Maps key/referrer notice — switched automatically to interactive OpenStreetMap / CARTO mode.");
            }} else {{
                var banner = document.getElementById("map-error-banner");
                if (banner) banner.style.display = "block";
            }}
        }};

        function buildLiveHtml(lp) {{
            var itemsHtml = lp.items.map(function(it) {{
                var linkHtml = it.link ? " <a href='" + escHtml(it.link) + "' target='_blank'>Source ↗</a>" : "";
                return "<div class='iw-item'>" +
                    "<b>" + escHtml(it.title) + "</b><br/>" +
                    "<span style='color:#64748b;font-size:10.5px;'>" + escHtml(it.source) + " · " + escHtml(it.gs) + " · " + escHtml(it.date) + "</span>" +
                    (it.summary ? "<div style='margin-top:3px;color:#334155;'>" + escHtml(it.summary) + linkHtml + "</div>" : linkHtml) +
                "</div>";
            }}).join("");
            return "<div class='iw-card'>" +
                (lp.image ? "<img src='" + escHtml(lp.image) + "' alt='" + escHtml(lp.name) + "' />" : "") +
                "<div class='iw-title'>🔴 " + escHtml(lp.name) + "</div>" +
                "<span class='iw-badge' style='background:#fee2e2;color:#991b1b;'>CURRENT AFFAIRS · " + escHtml(lp.scope.toUpperCase()) + "</span>" +
                "<span class='iw-badge' style='background:#e0e7ff;color:#3730a3;'>" + lp.items.length + " Story Tag(s)</span>" +
                itemsHtml +
            "</div>";
        }}

        function buildRiverHtml(r, isWest) {{
            var rivBadgeBg = isWest ? "#d1fae5" : "#dbeafe";
            var rivBadgeFg = isWest ? "#065f46" : "#1e40af";
            var rivDirLabel = isWest ? "⬅️ WEST-FLOWING" : "➡️ EAST-FLOWING";
            return "<div class='iw-card'>" +
                "<div class='iw-title'>🌊 " + escHtml(r.name) + "</div>" +
                "<span class='iw-badge' style='background:" + rivBadgeBg + ";color:" + rivBadgeFg + ";'>" + rivDirLabel + " · " + escHtml(r.region || "India") + "</span>" +
                "<span class='iw-badge' style='background:#fef3c7;color:#92400e;'>Length: " + escHtml(r.length_km || "Major Basin") + "</span>" +
                "<div class='iw-item' style='border-left-color:" + escHtml(r.color || "#2563eb") + ";'>" +
                    "<b>🧭 Course:</b> " + escHtml(r.origin || "") + " ➔ " + escHtml(r.mouth || r.drainage || "") + "<br/>" +
                    "<b>🏞️ Drainage:</b> " + escHtml(r.drainage || "") +
                "</div>" +
                "<div class='iw-item' style='border-left-color:#0d9488;margin-top:4px;'>" +
                    "<b>✨ Speciality:</b> " + escHtml(r.speciality || r.facts || "") + "<br/>" +
                    "<b>🔗 Tributaries / Projects:</b> " + escHtml(r.tributaries || "") + " | " + escHtml((r.dams || []).join(", ")) +
                "</div>" +
            "</div>";
        }}

        function buildRamsarHtml(rs) {{
            var qObj = rs.quick_mcq || {{}};
            var optsBtn = (qObj.options || []).map(function(op, oi) {{
                return "<button onclick=\\"checkMapMcq('" + rs.id + "'," + oi + ",this)\\" style='display:block;width:100%;text-align:left;margin-top:3px;padding:4px 6px;border:1px solid #cbd5e1;border-radius:5px;background:#fff;font-size:11px;'>" + escHtml(op) + "</button>";
            }}).join("");
            var savedNow = mapVault.indexOf(rs.id) !== -1;
            return "<div class='iw-card'>" +
                "<img src='" + escHtml(rs.hd_animal_image) + "' style='width:100%;height:160px;object-fit:contain;background:#0f172a;image-rendering:-webkit-optimize-contrast;border-radius:10px;' alt='" + escHtml(rs.animal_name) + "' />" +
                "<div class='iw-title'>🦩 " + escHtml(rs.name) + "</div>" +
                "<span class='iw-badge' style='background:#ccfbf1;color:#0f766e;'>RAMSAR · " + escHtml(rs.state) + "</span>" +
                "<span class='iw-badge' style='background:#fee2e2;color:#991b1b;'>IUCN: " + escHtml(rs.iucn) + "</span>" +
                "<span class='iw-badge' style='background:#fef3c7;color:#92400e;'>" + escHtml(rs.pyq_tag || '') + "</span>" +
                "<div class='iw-item' style='border-left-color:#0d9488;'>" +
                    "<b>🐾 Flagship:</b> " + escHtml(rs.animal_name) + " (<i>" + escHtml(rs.animal_scientific) + "</i> · " + escHtml(rs.wpa) + ")<br/>" +
                    escHtml(rs.animal_note) +
                "</div>" +
                "<div class='iw-item' style='border-left-color:#0284c7;margin-top:5px;'>" +
                    "<b>💧 Uniqueness (" + escHtml(rs.river_basin) + "):</b><br/>" + escHtml(rs.unique_features) +
                "</div>" +
                "<div style='display:flex;gap:6px;margin-top:7px;'>" +
                    "<button onclick=\\"toggleMapVault('" + rs.id + "',this)\\" style='flex:1;padding:5px 8px;border-radius:999px;border:1px solid #6366f1;background:#eef2ff;color:#3730a3;font-size:11px;font-weight:800;'>" + (savedNow ? "✅ Saved" : "🔖 + Vault") + "</button>" +
                    "<button onclick=\\"toggleMapMcqBox('" + rs.id + "')\\" style='flex:1;padding:5px 8px;border-radius:999px;border:1px solid #2563eb;background:#dbeafe;color:#1e40af;font-size:11px;font-weight:800;'>⚡ Quick MCQ</button>" +
                "</div>" +
                "<div id='map-mcq-" + rs.id + "' style='display:none;margin-top:6px;padding:7px;background:#eff6ff;border-left:3px solid #2563eb;border-radius:6px;font-size:11px;'>" +
                    "<b>" + escHtml(qObj.q || '') + "</b>" + optsBtn +
                    "<div id='map-mcq-ans-" + rs.id + "' style='margin-top:4px;font-weight:700;'></div>" +
                "</div>" +
            "</div>";
        }}

        function initLeafletFallback(noticeMsg) {{
            if (typeof L === "undefined") {{
                var banner = document.getElementById("map-error-banner");
                if (banner) {{
                    banner.style.display = "block";
                    banner.textContent = "Interactive map tiles unavailable offline. River & Ramsar cards below remain active.";
                }}
                return;
            }}
            usingLeaflet = true;
            map = null;
            searchablePins = [];
            var mapDiv = document.getElementById("gmap");
            if (leafletMap) {{ leafletMap.remove(); }}
            mapDiv.innerHTML = "";
            if (noticeMsg) {{
                var b = document.getElementById("map-error-banner");
                if (b) {{
                    b.style.display = "block";
                    b.style.background = "#eff6ff";
                    b.style.color = "#1e3a8a";
                    b.style.borderColor = "#bfdbfe";
                    b.textContent = noticeMsg;
                }}
            }}
            var lbl = document.getElementById("map-engine-label");
            if (lbl) lbl.textContent = "OpenStreetMap / CARTO Atlas · Click any river line or pin for UPSC/KEA details";

            var isMobile = window.innerWidth <= 640;
            leafletMap = L.map("gmap", {{ center: [21.5, 78.5], zoom: isMobile ? 3 : 4 }});
            var voyager = L.tileLayer("https://{{s}}.basemaps.cartocdn.com/rastertiles/voyager/{{z}}/{{x}}/{{y}}{{r}}.png", {{
                attribution: "&copy; OpenStreetMap &copy; CARTO",
                maxZoom: 18
            }}).addTo(leafletMap);
            var topo = L.tileLayer("https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png", {{
                attribution: "&copy; OpenStreetMap",
                maxZoom: 18
            }});
            L.control.layers({{"CARTO Voyager": voyager, "OpenStreetMap": topo}}, null, {{position: "topleft"}}).addTo(leafletMap);

            leafletLayers = {{
                live: L.layerGroup().addTo(leafletMap),
                ramsar: L.layerGroup().addTo(leafletMap),
                world: L.layerGroup().addTo(leafletMap),
                nation: L.layerGroup().addTo(leafletMap),
                kar: L.layerGroup().addTo(leafletMap),
                east: L.layerGroup().addTo(leafletMap),
                west: L.layerGroup().addTo(leafletMap),
                kaprot: L.layerGroup().addTo(leafletMap)
            }};

            function lDot(lat, lon, color, radius, title, html, grpList, searchTxt) {{
                var m = L.circleMarker([lat, lon], {{
                    radius: radius,
                    fillColor: color,
                    color: "#ffffff",
                    weight: 2,
                    opacity: 1,
                    fillOpacity: 0.94
                }}).bindTooltip(title).bindPopup(html, {{ maxWidth: 320 }});
                grpList.forEach(function(g) {{ m.addTo(leafletLayers[g]); }});
                searchablePins.push({{ text: searchTxt.toLowerCase(), marker: m, html: html, lat: lat, lng: lon }});
                return m;
            }}

            livePlacesData.forEach(function(lp) {{
                var isWorld = lp.scope === "World";
                var color = isWorld ? "#e11d48" : (lp.scope === "Karnataka" ? "#f97316" : "#ef4444");
                var grps = ["live", isWorld ? "world" : "nation"];
                var hay = lp.name + " " + lp.scope + " " + lp.items.map(function(x) {{ return x.title; }}).join(" ");
                lDot(lp.lat, lp.lon, color, 8, lp.name + " (" + lp.scope + ")", buildLiveHtml(lp), grps, hay);
            }});

            worldData.forEach(function(w) {{
                var html = "<div class='iw-card'><div class='iw-title'>🌍 " + escHtml(w.name) + "</div><span class='iw-badge' style='background:#e0f2fe;color:#0369a1;'>" + escHtml(w.category) + " · WORLD</span><div class='iw-item' style='border-left-color:#0284c7;'>" + escHtml(w.facts) + "</div></div>";
                lDot(w.lat, w.lon, "#0284c7", 6.5, w.name, html, ["world"], w.name + " " + w.category + " world");
            }});

            indiaData.forEach(function(ind) {{
                var html = "<div class='iw-card'><div class='iw-title'>🇮🇳 " + escHtml(ind.name) + "</div><span class='iw-badge' style='background:#dbeafe;color:#1e40af;'>" + escHtml(ind.category) + " · INDIA</span><div class='iw-item' style='border-left-color:#2563eb;'>" + escHtml(ind.facts) + "</div></div>";
                lDot(ind.lat, ind.lon, "#2563eb", 6.5, ind.name, html, ["nation"], ind.name + " " + ind.category + " india");
            }});

            riversData.forEach(function(r) {{
                var isWest = r.flow_direction === "West-Flowing";
                var col = r.color || (isWest ? "#10b981" : "#2563eb");
                var grp = isWest ? "west" : "east";
                var rivHtml = buildRiverHtml(r, isWest);
                var poly = L.polyline(r.coords, {{ color: col, weight: r.weight || 4, opacity: 0.88 }}).bindPopup(rivHtml, {{ maxWidth: 320 }});
                poly.addTo(leafletLayers[grp]);
                var mid = r.coords[Math.floor(r.coords.length / 2)] || r.coords[0];
                lDot(mid[0], mid[1], col, 5.5, r.name, rivHtml, [grp], r.name + " " + (r.region || "") + " " + (r.flow_direction || "") + " " + (r.tributaries || "") + " river");
            }});

            damsData.forEach(function(d) {{
                var html = "<div class='iw-card'><img src='" + escHtml(d.image) + "' alt='" + escHtml(d.name) + "' /><div class='iw-title'>💧 " + escHtml(d.name) + "</div><span class='iw-badge' style='background:#fee2e2;color:#991b1b;'>River: " + escHtml(d.river) + "</span><span class='iw-badge' style='background:#fef3c7;color:#92400e;'>Cap: " + escHtml(d.capacity) + "</span><div class='iw-item' style='border-left-color:#dc2626;'><b>" + escHtml(d.district) + ":</b> " + escHtml(d.news) + "</div></div>";
                lDot(d.lat, d.lon, "#dc2626", 7, d.name, html, ["kar"], d.name + " " + d.river + " " + d.district);
            }});

            districtsData.forEach(function(dt) {{
                var html = "<div class='iw-card'><img src='" + escHtml(dt.img) + "' alt='" + escHtml(dt.name) + "' /><div class='iw-title'>📍 " + escHtml(dt.name) + "</div><span class='iw-badge' style='background:#fef3c7;color:#92400e;'>HQ: " + escHtml(dt.hq) + "</span><span class='iw-badge' style='background:#e0e7ff;color:#3730a3;'>" + escHtml(dt.div) + " Division</span><div class='iw-item' style='border-left-color:#f59e0b;'><b>What Happened Here:</b><br/>" + escHtml(dt.news) + "</div></div>";
                lDot(dt.lat, dt.lon, "#f59e0b", 5.8, dt.name, html, ["kar"], dt.name + " " + dt.hq + " " + dt.div + " karnataka");
            }});

            ramsarData.forEach(function(rs) {{
                lDot(rs.lat, rs.lon, "#0d9488", 8, rs.name + " · " + rs.animal_name, buildRamsarHtml(rs), ["ramsar"], rs.name + " " + rs.state + " " + rs.animal_name + " ramsar " + rs.river_basin);
            }});

            kaProtData.forEach(function(kp) {{
                var html = "<div class='iw-card'><div class='iw-title'>🌳 " + escHtml(kp.name) + "</div><span class='iw-badge' style='background:#dcfce7;color:#166534;'>" + escHtml(kp.type) + "</span><span class='iw-badge' style='background:#fef3c7;color:#92400e;'>" + escHtml(kp.district) + "</span><div class='iw-item' style='border-left-color:#16a34a;'>" + escHtml(kp.facts) + "</div></div>";
                lDot(kp.lat, kp.lon, "#16a34a", 7, kp.name, html, ["kaprot"], kp.name + " " + kp.district + " " + kp.type + " karnataka");
            }});
        }}

        function initYouToUpscMap() {{
            var isMobile = window.innerWidth <= 640;
            map = new google.maps.Map(document.getElementById("gmap"), {{
                center: {{ lat: 21.5, lng: 78.5 }},
                zoom: isMobile ? 3 : 4,
                mapTypeId: google.maps.MapTypeId.ROADMAP,
                mapTypeControl: true,
                mapTypeControlOptions: {{
                    style: google.maps.MapTypeControlStyle.DROPDOWN_MENU,
                    position: google.maps.ControlPosition.TOP_LEFT
                }},
                streetViewControl: false,
                fullscreenControl: true,
                gestureHandling: "greedy"
            }});

            // 1. Live Current Affairs Places in News (World, Nation, Karnataka)
            livePlacesData.forEach(function(lp) {{
                var isWorld = lp.scope === "World";
                var color = isWorld ? "#e11d48" : (lp.scope === "Karnataka" ? "#f97316" : "#ef4444");
                var marker = new google.maps.Marker({{
                    position: {{ lat: lp.lat, lng: lp.lon }},
                    map: map,
                    title: lp.name + " (" + lp.scope + ")",
                    icon: makeDotIcon(color, 9.5),
                    zIndex: 900
                }});

                var itemsHtml = lp.items.map(function(it) {{
                    var linkHtml = it.link ? " <a href='" + escHtml(it.link) + "' target='_blank'>Source ↗</a>" : "";
                    return "<div class='iw-item'>" +
                        "<b>" + escHtml(it.title) + "</b><br/>" +
                        "<span style='color:#64748b;font-size:10.5px;'>" + escHtml(it.source) + " · " + escHtml(it.gs) + " · " + escHtml(it.date) + "</span>" +
                        (it.summary ? "<div style='margin-top:3px;color:#334155;'>" + escHtml(it.summary) + linkHtml + "</div>" : linkHtml) +
                    "</div>";
                }}).join("");

                var html = "<div class='iw-card'>" +
                    (lp.image ? "<img src='" + escHtml(lp.image) + "' alt='" + escHtml(lp.name) + "' />" : "") +
                    "<div class='iw-title'>🔴 " + escHtml(lp.name) + "</div>" +
                    "<span class='iw-badge' style='background:#fee2e2;color:#991b1b;'>CURRENT AFFAIRS · " + escHtml(lp.scope.toUpperCase()) + "</span>" +
                    "<span class='iw-badge' style='background:#e0e7ff;color:#3730a3;'>" + lp.items.length + " Story Tag(s)</span>" +
                    itemsHtml +
                "</div>";

                marker.addListener("click", function() {{ openIW(marker, html); }});
                groups.live.push(marker);
                if (isWorld) groups.world.push(marker);
                else groups.nation.push(marker);
                var haystack = (lp.name + " " + lp.scope + " " + lp.items.map(function(x) {{ return x.title; }}).join(" ")).toLowerCase();
                searchablePins.push({{ text: haystack, marker: marker, html: html, lat: lp.lat, lng: lp.lon }});
            }});

            // 2. World Strategic Straits, Peaks & Hotspots
            worldData.forEach(function(w) {{
                var marker = new google.maps.Marker({{
                    position: {{ lat: w.lat, lng: w.lon }},
                    map: map,
                    title: w.name,
                    icon: makeDotIcon("#0284c7", 7.5),
                    zIndex: 500
                }});
                var html = "<div class='iw-card'>" +
                    "<div class='iw-title'>🌍 " + escHtml(w.name) + "</div>" +
                    "<span class='iw-badge' style='background:#e0f2fe;color:#0369a1;'>" + escHtml(w.category) + " · WORLD</span>" +
                    "<div class='iw-item' style='border-left-color:#0284c7;'>" + escHtml(w.facts) + "</div>" +
                "</div>";
                marker.addListener("click", function() {{ openIW(marker, html); }});
                groups.world.push(marker);
                searchablePins.push({{ text: (w.name + " " + w.category + " world").toLowerCase(), marker: marker, html: html, lat: w.lat, lng: w.lon }});
            }});

            // 3. India Strategic Dams, Himalayan Passes & Parks
            indiaData.forEach(function(ind) {{
                var marker = new google.maps.Marker({{
                    position: {{ lat: ind.lat, lng: ind.lon }},
                    map: map,
                    title: ind.name,
                    icon: makeDotIcon("#2563eb", 7.5),
                    zIndex: 600
                }});
                var html = "<div class='iw-card'>" +
                    "<div class='iw-title'>🇮🇳 " + escHtml(ind.name) + "</div>" +
                    "<span class='iw-badge' style='background:#dbeafe;color:#1e40af;'>" + escHtml(ind.category) + " · INDIA</span>" +
                    "<div class='iw-item' style='border-left-color:#2563eb;'>" + escHtml(ind.facts) + "</div>" +
                "</div>";
                marker.addListener("click", function() {{ openIW(marker, html); }});
                groups.nation.push(marker);
                searchablePins.push({{ text: (ind.name + " " + ind.category + " india").toLowerCase(), marker: marker, html: html, lat: ind.lat, lng: ind.lon }});
            }});

            // 4. India & Karnataka East-vs-West Flowing Rivers (Clickable Polylines + Directional Arrows)
            riversData.forEach(function(r) {{
                var isWest = r.flow_direction === "West-Flowing";
                var pathCoords = r.coords.map(function(pt) {{ return {{ lat: pt[0], lng: pt[1] }}; }});
                var arrowSymbol = {{ path: google.maps.SymbolPath.FORWARD_CLOSED_ARROW, scale: 2.6, strokeColor: r.color || (isWest ? "#059669" : "#2563eb") }};
                var poly = new google.maps.Polyline({{
                    path: pathCoords,
                    geodesic: true,
                    strokeColor: r.color || (isWest ? "#10b981" : "#2563eb"),
                    strokeOpacity: 0.88,
                    strokeWeight: r.weight || 4,
                    icons: [{{ icon: arrowSymbol, offset: "25%", repeat: "110px" }}],
                    clickable: true,
                    map: map
                }});
                var midPt = pathCoords[Math.floor(pathCoords.length / 2)] || pathCoords[0];
                var rivBadgeBg = isWest ? "#d1fae5" : "#dbeafe";
                var rivBadgeFg = isWest ? "#065f46" : "#1e40af";
                var rivDirLabel = isWest ? "⬅️ WEST-FLOWING" : "➡️ EAST-FLOWING";
                var rivHtml = "<div class='iw-card'>" +
                    "<div class='iw-title'>🌊 " + escHtml(r.name) + "</div>" +
                    "<span class='iw-badge' style='background:" + rivBadgeBg + ";color:" + rivBadgeFg + ";'>" + rivDirLabel + " · " + escHtml(r.region || "India") + "</span>" +
                    "<span class='iw-badge' style='background:#fef3c7;color:#92400e;'>Length: " + escHtml(r.length_km || "Major Basin") + "</span>" +
                    "<div class='iw-item' style='border-left-color:" + escHtml(r.color || "#2563eb") + ";'>" +
                        "<b>🧭 Course:</b> " + escHtml(r.origin || "") + " ➔ " + escHtml(r.mouth || r.drainage || "") + "<br/>" +
                        "<b>🏞️ Drainage:</b> " + escHtml(r.drainage || "") +
                    "</div>" +
                    "<div class='iw-item' style='border-left-color:#0d9488;margin-top:4px;'>" +
                        "<b>✨ Speciality:</b> " + escHtml(r.speciality || r.facts || "") + "<br/>" +
                        "<b>🔗 Tributaries / Projects:</b> " + escHtml(r.tributaries || "") + " | " + escHtml((r.dams || []).join(", ")) +
                    "</div>" +
                "</div>";
                var rivMarker = new google.maps.Marker({{
                    position: midPt,
                    map: map,
                    title: r.name + " (" + rivDirLabel + ")",
                    icon: makeDotIcon(isWest ? "#10b981" : "#2563eb", 6.2),
                    zIndex: 660
                }});
                rivMarker.addListener("click", function() {{ openIW(rivMarker, rivHtml); }});
                poly.addListener("click", function(ev) {{
                    if (ev && ev.latLng) {{
                        rivMarker.setPosition(ev.latLng);
                    }}
                    openIW(rivMarker, rivHtml);
                }});
                if (isWest) {{
                    groups.west.push(poly);
                    groups.west.push(rivMarker);
                }} else {{
                    groups.east.push(poly);
                    groups.east.push(rivMarker);
                }}
                searchablePins.push({{
                    text: (r.name + " " + (r.region || "") + " " + (r.flow_direction || "") + " " + (r.tributaries || "") + " " + (r.drainage || "") + " river").toLowerCase(),
                    marker: rivMarker,
                    html: rivHtml,
                    lat: midPt.lat,
                    lng: midPt.lng
                }});
            }});

            // 5. Karnataka Mega Dams
            damsData.forEach(function(d) {{
                var marker = new google.maps.Marker({{
                    position: {{ lat: d.lat, lng: d.lon }},
                    map: map,
                    title: d.name,
                    icon: makeDotIcon("#dc2626", 8),
                    zIndex: 750
                }});
                var html = "<div class='iw-card'>" +
                    "<img src='" + escHtml(d.image) + "' alt='" + escHtml(d.name) + "' />" +
                    "<div class='iw-title'>💧 " + escHtml(d.name) + "</div>" +
                    "<span class='iw-badge' style='background:#fee2e2;color:#991b1b;'>River: " + escHtml(d.river) + "</span>" +
                    "<span class='iw-badge' style='background:#fef3c7;color:#92400e;'>Cap: " + escHtml(d.capacity) + "</span>" +
                    "<div class='iw-item' style='border-left-color:#dc2626;'><b>" + escHtml(d.district) + ":</b> " + escHtml(d.news) + "</div>" +
                "</div>";
                marker.addListener("click", function() {{ openIW(marker, html); }});
                groups.kar.push(marker);
                searchablePins.push({{ text: (d.name + " " + d.river + " " + d.district).toLowerCase(), marker: marker, html: html, lat: d.lat, lng: d.lon }});
            }});

            // 6. All 31 Karnataka Districts
            districtsData.forEach(function(dt) {{
                var marker = new google.maps.Marker({{
                    position: {{ lat: dt.lat, lng: dt.lon }},
                    map: map,
                    title: dt.name + " (" + dt.div + " Div)",
                    icon: makeDotIcon("#f59e0b", 6.5),
                    zIndex: 700
                }});
                var html = "<div class='iw-card'>" +
                    "<img src='" + escHtml(dt.img) + "' alt='" + escHtml(dt.name) + "' />" +
                    "<div class='iw-title'>📍 " + escHtml(dt.name) + "</div>" +
                    "<span class='iw-badge' style='background:#fef3c7;color:#92400e;'>HQ: " + escHtml(dt.hq) + "</span>" +
                    "<span class='iw-badge' style='background:#e0e7ff;color:#3730a3;'>" + escHtml(dt.div) + " Division</span>" +
                    "<div class='iw-item' style='border-left-color:#f59e0b;'><b>What Happened Here:</b><br/>" + escHtml(dt.news) + "</div>" +
                "</div>";
                marker.addListener("click", function() {{ openIW(marker, html); }});
                groups.kar.push(marker);
                searchablePins.push({{ text: (dt.name + " " + dt.hq + " " + dt.div + " karnataka").toLowerCase(), marker: marker, html: html, lat: dt.lat, lng: dt.lon }});
            }});

            // 7. India Ramsar Wetlands with Unique Flagship Animal HD Portraits + Quick MCQ & + Vault
            ramsarData.forEach(function(rs) {{
                var marker = new google.maps.Marker({{
                    position: {{ lat: rs.lat, lng: rs.lon }},
                    map: map,
                    title: rs.name + " · " + rs.animal_name,
                    icon: makeDotIcon("#0d9488", 9.5),
                    zIndex: 850
                }});
                var qObj = rs.quick_mcq || {{}};
                var optsBtn = (qObj.options || []).map(function(op, oi) {{
                    return "<button onclick=\\"checkMapMcq('" + rs.id + "'," + oi + ",this)\\" style='display:block;width:100%;text-align:left;margin-top:3px;padding:4px 6px;border:1px solid #cbd5e1;border-radius:5px;background:#fff;font-size:11px;'>" + escHtml(op) + "</button>";
                }}).join("");
                var html = "<div class='iw-card'>" +
                    "<img src='" + escHtml(rs.hd_animal_image) + "' style='width:100%;height:160px;object-fit:contain;background:#0f172a;image-rendering:-webkit-optimize-contrast;border-radius:10px;' alt='" + escHtml(rs.animal_name) + "' />" +
                    "<div class='iw-title'>🦩 " + escHtml(rs.name) + "</div>" +
                    "<span class='iw-badge' style='background:#ccfbf1;color:#0f766e;'>RAMSAR · " + escHtml(rs.state) + "</span>" +
                    "<span class='iw-badge' style='background:#fee2e2;color:#991b1b;'>IUCN: " + escHtml(rs.iucn) + "</span>" +
                    "<span class='iw-badge' style='background:#fef3c7;color:#92400e;'>" + escHtml(rs.pyq_tag || '') + "</span>" +
                    "<div class='iw-item' style='border-left-color:#0d9488;'>" +
                        "<b>🐾 Flagship:</b> " + escHtml(rs.animal_name) + " (<i>" + escHtml(rs.animal_scientific) + "</i> · " + escHtml(rs.wpa) + ")<br/>" +
                        escHtml(rs.animal_note) +
                    "</div>" +
                    "<div class='iw-item' style='border-left-color:#0284c7;margin-top:5px;'>" +
                        "<b>💧 Uniqueness (" + escHtml(rs.river_basin) + "):</b><br/>" + escHtml(rs.unique_features) +
                    "</div>" +
                    "<div style='display:flex;gap:6px;margin-top:7px;'>" +
                        "<button onclick=\\"toggleMapVault('" + rs.id + "',this)\\" style='flex:1;padding:5px 8px;border-radius:999px;border:1px solid #6366f1;background:#eef2ff;color:#3730a3;font-size:11px;font-weight:800;'>🔖 + Vault</button>" +
                        "<button onclick=\\"toggleMapMcqBox('" + rs.id + "')\\" style='flex:1;padding:5px 8px;border-radius:999px;border:1px solid #2563eb;background:#dbeafe;color:#1e40af;font-size:11px;font-weight:800;'>⚡ Quick MCQ</button>" +
                    "</div>" +
                    "<div id='map-mcq-" + rs.id + "' style='display:none;margin-top:6px;padding:7px;background:#eff6ff;border-left:3px solid #2563eb;border-radius:6px;font-size:11px;'>" +
                        "<b>" + escHtml(qObj.q || '') + "</b>" + optsBtn +
                        "<div id='map-mcq-ans-" + rs.id + "' style='margin-top:4px;font-weight:700;'></div>" +
                    "</div>" +
                "</div>";
                marker.addListener("click", function() {{ openIW(marker, html); }});
                groups.ramsar.push(marker);
                searchablePins.push({{ text: (rs.name + " " + rs.state + " " + rs.animal_name + " ramsar " + rs.river_basin).toLowerCase(), marker: marker, html: html, lat: rs.lat, lng: rs.lon }});
            }});

            // 8. Karnataka Protected Areas & State Wetlands Overlay
            kaProtData.forEach(function(kp) {{
                var marker = new google.maps.Marker({{
                    position: {{ lat: kp.lat, lng: kp.lon }},
                    map: map,
                    title: kp.name + " (" + kp.type + ")",
                    icon: makeDotIcon("#16a34a", 8.5),
                    zIndex: 820
                }});
                var html = "<div class='iw-card'>" +
                    "<div class='iw-title'>🌳 " + escHtml(kp.name) + "</div>" +
                    "<span class='iw-badge' style='background:#dcfce7;color:#166534;'>" + escHtml(kp.type) + "</span>" +
                    "<span class='iw-badge' style='background:#fef3c7;color:#92400e;'>" + escHtml(kp.district) + "</span>" +
                    "<div class='iw-item' style='border-left-color:#16a34a;'>" + escHtml(kp.facts) + "</div>" +
                "</div>";
                marker.addListener("click", function() {{ openIW(marker, html); }});
                groups.kaprot.push(marker);
                searchablePins.push({{ text: (kp.name + " " + kp.district + " " + kp.type + " karnataka").toLowerCase(), marker: marker, html: html, lat: kp.lat, lng: kp.lon }});
            }});
        }}

        var preSavedRamsar = {pre_saved_json};
        var mapVault = [];
        try {{ mapVault = JSON.parse(localStorage.getItem("yt_ramsar_vault") || "[]"); }} catch (e) {{}}
        preSavedRamsar.forEach(function(rid) {{
            if (mapVault.indexOf(rid) === -1) mapVault.push(rid);
        }});
        function toggleMapVault(id, btn) {{
            var i = mapVault.indexOf(id);
            var op = "add";
            if (i === -1) {{ mapVault.push(id); btn.textContent = "✅ Saved (" + mapVault.length + ")"; }}
            else {{ mapVault.splice(i, 1); btn.textContent = "🔖 + Vault"; op = "del"; }}
            try {{ localStorage.setItem("yt_ramsar_vault", JSON.stringify(mapVault)); }} catch (e) {{}}
            try {{
                if (window.parent && window.parent !== window) {{
                    window.parent.postMessage({{ type: "yt_vault_op", id: "ramsar_" + id, op: op }}, "*");
                }}
            }} catch (e) {{}}
        }}
        function toggleMapMcqBox(id) {{
            var el = document.getElementById("map-mcq-" + id);
            if (el) el.style.display = el.style.display === "none" ? "block" : "none";
        }}
        function checkMapMcq(id, oi, btn) {{
            var rs = ramsarData.find(function(x) {{ return x.id === id; }});
            if (!rs || !rs.quick_mcq) return;
            var ok = oi === rs.quick_mcq.ans;
            btn.style.background = ok ? "#dcfce7" : "#fee2e2";
            btn.style.borderColor = ok ? "#16a34a" : "#dc2626";
            var box = document.getElementById("map-mcq-ans-" + id);
            if (box) {{
                box.style.color = ok ? "#15803d" : "#991b1b";
                box.textContent = (ok ? "✅ Correct! " : "❌ Correct: " + rs.quick_mcq.options[rs.quick_mcq.ans] + " — ") + rs.quick_mcq.exp;
            }}
        }}

        document.addEventListener("pointerdown", function(ev) {{
            var p = document.createElement("div");
            p.className = "map-ping-fx";
            p.style.left = ev.clientX + "px";
            p.style.top = ev.clientY + "px";
            document.body.appendChild(p);
            setTimeout(function() {{ if (p.parentNode) p.parentNode.removeChild(p); }}, 620);
        }});

        function toggleGroup(name) {{
            groupVisible[name] = !groupVisible[name];
            var btn = document.getElementById("btn-" + name);
            if (btn) btn.classList.toggle("active", groupVisible[name]);
            if (usingLeaflet && leafletMap && leafletLayers && leafletLayers[name]) {{
                if (groupVisible[name]) leafletLayers[name].addTo(leafletMap);
                else leafletMap.removeLayer(leafletLayers[name]);
                return;
            }}
            groups[name].forEach(function(item) {{
                item.setMap(groupVisible[name] ? map : null);
            }});
        }}

        function jumpViewport(preset) {{
            var targetLat = 21.5, targetLng = 78.5, targetZoom = (window.innerWidth <= 640 ? 4 : 5);
            if (preset === "world") {{
                targetLat = 20.0; targetLng = 25.0; targetZoom = 2;
            }} else if (preset === "karnataka") {{
                targetLat = 14.8; targetLng = 75.8; targetZoom = 7;
            }} else if (preset === "ramsar") {{
                targetLat = 22.8; targetLng = 81.5; targetZoom = (window.innerWidth <= 640 ? 4 : 5);
            }}
            if (usingLeaflet && leafletMap) {{
                leafletMap.setView([targetLat, targetLng], targetZoom);
                return;
            }}
            if (!map) return;
            map.setCenter({{ lat: targetLat, lng: targetLng }});
            map.setZoom(targetZoom);
        }}

        function filterAndJump(ev) {{
            var q = (document.getElementById("placeSearch").value || "").trim().toLowerCase();
            if (!q) return;
            var hit = searchablePins.find(function(p) {{ return p.text.indexOf(q) !== -1; }});
            if (!hit || (ev.key !== "Enter" && q.length < 4)) return;
            if (usingLeaflet && leafletMap) {{
                leafletMap.setView([hit.lat, hit.lng], 6);
                if (ev.key === "Enter" && hit.marker && hit.marker.openPopup) {{
                    hit.marker.openPopup();
                }}
                return;
            }}
            if (!map) return;
            map.panTo({{ lat: hit.lat, lng: hit.lng }});
            map.setZoom(6);
            if (ev.key === "Enter") {{
                openIW(hit.marker, hit.html);
            }}
        }}
    </script>
    {maps_script_tag}
</body>
</html>
"""
    return html_code
