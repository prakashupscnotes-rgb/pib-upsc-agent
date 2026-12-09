"""
Interactive Animated Forest Habitat Scene for the Wildlife Tab:
- Biome Switcher: Himalayan, Wetlands / Ramsar, Western Ghats, Grasslands & Desert + Karnataka Protected Highlight
- Smooth animations: jumping river fish, water ripples, swaying canopy trees, drifting alpine mist
- Talking animal narrators presenting UPSC current affairs inside speech bubbles with IUCN, WPA 1972 & PYQ tags
- In-canvas Popup Action Buttons: '+ Vault' bookmarking & 'Quick MCQ' testing IUCN / WPA / Protected Area overlap
"""

import json
from typing import List, Dict, Any, Optional
import media_verifier
import portal_content
import thematic_assets


def get_forest_narrators() -> List[Dict[str, Any]]:
    """Returns enriched interactive animal narrators across 4 Indian biomes with HD Wikipedia images."""
    narrators = [
        {
            "id": "snow_leopard",
            "vault_id": "species_snow_leopard",
            "name": "Snow Leopard",
            "scientific": "Panthera uncia",
            "wiki_title": "Snow leopard",
            "fallback": "static/species/snow_leopard.jpg",
            "biome": "Himalayan",
            "is_karnataka": False,
            "habitat": "Hemis NP & Changthang (4,200 m)",
            "iucn": "Vulnerable",
            "wpa": "Schedule I",
            "cites": "Appendix I",
            "pyq_tag": "UPSC Prelims 2024 · SPAI Census",
            "badge_color": "#ea580c",
            "speech": "Up here across Ladakh, Himachal & Sikkim, WII's first systematic SPAI census confirmed 718 of us! Ladakh leads India with 477 snow leopards safeguarding fragile alpine glaciers.",
            "mcq_q": "Under WII's first Snow Leopard Population Assessment in India (SPAI), which UT/State recorded the highest count (~477 individuals)?",
            "mcq_opts": ["Ladakh", "Sikkim", "Arunachal Pradesh", "Uttarakhand"],
            "mcq_ans": 0,
            "mcq_exp": "Ladakh accounted for 477 out of India's 718 recorded snow leopards, surveyed via Hemis & Kibber camera-trap grids.",
            "pos_x": 14,
            "pos_y": 28,
        },
        {
            "id": "black_necked_crane",
            "vault_id": "species_black_necked_crane",
            "name": "Black-necked Crane",
            "scientific": "Grus nigricollis",
            "wiki_title": "Black-necked crane",
            "fallback": "https://upload.wikimedia.org/wikipedia/commons/6/63/Black-necked_crane_Tso_Kar.jpg",
            "biome": "Himalayan",
            "is_karnataka": False,
            "habitat": "Tso Kar Ramsar Complex (Ladakh)",
            "iucn": "Near Threatened",
            "wpa": "Schedule I",
            "cites": "Appendix I",
            "pyq_tag": "UPSC Prelims 2021 · Tso Kar Twin Lakes",
            "badge_color": "#0284c7",
            "speech": "As Ladakh's State Bird, we nest right beside the Startsapuk Tso freshwater basin feeding hypersaline Tso Kar ('White Lake') at 4,530 m!",
            "mcq_q": "Tso Kar Ramsar Complex pairs hypersaline Tso Kar with which freshwater wetland critical to Black-necked Cranes?",
            "mcq_opts": ["Startsapuk Tso", "Pangong Tso", "Wular Lake", "Renuka Lake"],
            "mcq_ans": 0,
            "mcq_exp": "Startsapuk Tso supplies freshwater inflow into hypersaline Tso Kar across Ladakh's Changthang plateau.",
            "pos_x": 30,
            "pos_y": 23,
        },
        {
            "id": "hornbill",
            "vault_id": "species_hornbill",
            "name": "Great Indian Hornbill",
            "scientific": "Buceros bicornis",
            "wiki_title": "Great hornbill",
            "fallback": "https://upload.wikimedia.org/wikipedia/commons/b/b7/Great_hornbill_male_at_Thattekad.jpg",
            "biome": "Western Ghats",
            "is_karnataka": True,
            "habitat": "Kali TR (Dandeli, Karnataka) & Pakke",
            "iucn": "Vulnerable",
            "wpa": "Schedule I",
            "cites": "Appendix I",
            "pyq_tag": "UPSC Prelims 2016 · Western Ghats Canopy",
            "badge_color": "#d97706",
            "speech": "Gliding across Karnataka's Kali–Dandeli reserve and Arunachal's Pakke forests! Grassroots nest-adoption guards keep our giant fig-seed rainforest highways flourishing.",
            "mcq_q": "Why are Great Hornbills key indicator birds for intact tropical rainforests like Kali TR (Karnataka)?",
            "mcq_opts": [
                "They require mature hollow trees for sealed nesting & disperse large rainforest fruits",
                "They breed inside coastal salt pans",
                "They nest exclusively in dry desert scrubs",
                "They hunt aquatic river dolphins"
            ],
            "mcq_ans": 0,
            "mcq_exp": "Hornbills nest in ancient old-growth tree cavities and disperse large-seeded climax forest trees.",
            "pos_x": 47,
            "pos_y": 25,
        },
        {
            "id": "bustard",
            "vault_id": "species_great_indian_bustard",
            "name": "Great Indian Bustard",
            "scientific": "Ardeotis nigriceps",
            "wiki_title": "Great Indian bustard",
            "fallback": "static/species/great_indian_bustard.jpg",
            "biome": "Grasslands & Desert",
            "is_karnataka": True,
            "habitat": "Desert NP & Ranebennur (Karnataka)",
            "iucn": "Critically Endangered",
            "wpa": "Schedule I",
            "cites": "Appendix I",
            "pyq_tag": "UPSC Prelims 2020 · Desert NP & SC Order",
            "badge_color": "#991b1b",
            "speech": "Alert from the Thar grasslands! The Supreme Court's expert committee balances green solar corridors with underground power cables so fewer than 150 of us fly safely.",
            "mcq_q": "What is the IUCN status of Great Indian Bustard & key threat highlighted by the Supreme Court?",
            "mcq_opts": [
                "Critically Endangered · Overhead high-voltage power transmission collisions",
                "Least Concern · Mangrove deforestation",
                "Vulnerable · Coral bleaching",
                "Near Threatened · Glacier retreat"
            ],
            "mcq_ans": 0,
            "mcq_exp": "IUCN lists Ardeotis nigriceps as Critically Endangered (WPA Schedule I); poor frontal vision causes deadly wire strikes.",
            "pos_x": 83,
            "pos_y": 31,
        },
        {
            "id": "tiger",
            "vault_id": "species_bengal_tiger",
            "name": "Bengal Tiger",
            "scientific": "Panthera tigris tigris",
            "wiki_title": "Bengal tiger",
            "fallback": "static/species/bengal_tiger.jpg",
            "biome": "Western Ghats",
            "is_karnataka": True,
            "habitat": "Bandipur & Nagarahole (Karnataka)",
            "iucn": "Endangered",
            "wpa": "Schedule I",
            "cites": "Appendix I",
            "pyq_tag": "UPSC Prelims 2020 · Nilgiri Biosphere TRs",
            "badge_color": "#dc2626",
            "speech": "Roaming Bandipur & Nagarahole! With 563+ tigers in Karnataka, AI thermal anti-poaching cameras and NTCA corridor maps safeguard South India's tiger heartland.",
            "mcq_q": "Which Karnataka Tiger Reserves lie directly within the UNESCO Nilgiri Biosphere Reserve?",
            "mcq_opts": ["Bandipur & Nagarahole", "Kali & Bhadra only", "Ranganathittu & Magadi", "Attiveri & Kokrebellur"],
            "mcq_ans": 0,
            "mcq_exp": "Bandipur and Nagarahole TRs form core components of the interstate Nilgiri Biosphere Reserve.",
            "pos_x": 22,
            "pos_y": 55,
        },
        {
            "id": "king_cobra",
            "vault_id": "species_king_cobra",
            "name": "King Cobra",
            "scientific": "Ophiophagus hannah",
            "wiki_title": "King cobra",
            "fallback": "https://upload.wikimedia.org/wikipedia/commons/4/4d/12_-_The_Mystical_King_Cobra_and_Coffee_Forests.jpg",
            "biome": "Western Ghats",
            "is_karnataka": True,
            "habitat": "Agumbe & Someshwara WLS (Karnataka)",
            "iucn": "Vulnerable",
            "wpa": "Schedule II",
            "cites": "Appendix II",
            "pyq_tag": "KEA / KPSC · Agumbe Rainforest Hub",
            "badge_color": "#059669",
            "speech": "From Agumbe Rainforest Station in Shivamogga, Karnataka — we are the world's only snakes that build leaf-litter nests! Western Ghats lineages require shola corridor safety.",
            "mcq_q": "Which region in Karnataka hosts India's foremost radio-telemetry research station for King Cobras?",
            "mcq_opts": ["Agumbe (Shivamogga)", "Pavagada (Tumakuru)", "Raichur Doab", "Vijayapura"],
            "mcq_ans": 0,
            "mcq_exp": "Agumbe Rainforest Research Station (ARRS) in Shivamogga Western Ghats pioneered King Cobra telemetry.",
            "pos_x": 65,
            "pos_y": 53,
        },
        {
            "id": "otter",
            "vault_id": "species_smooth_otter",
            "name": "Smooth-Coated Otter",
            "scientific": "Lutrogale perspicillata",
            "wiki_title": "Smooth-coated otter",
            "fallback": "https://upload.wikimedia.org/wikipedia/commons/1/14/Smooth-coated_otter_Lutrogale_perspicillata_Kabini.jpg",
            "biome": "Wetlands / Ramsar",
            "is_karnataka": True,
            "habitat": "Ranganathittu Ramsar & Kabini (Karnataka)",
            "iucn": "Vulnerable",
            "wpa": "Schedule I",
            "cites": "Appendix I",
            "pyq_tag": "KEA 2023–24 · Karnataka 1st Ramsar Site",
            "badge_color": "#0d9488",
            "speech": "Swimming around Ranganathittu's 6 Cauvery islets in Mandya — Karnataka's flagship Ramsar wetland! Healthy otter families signal clean, free-flowing Cauvery habitats.",
            "mcq_q": "Smooth-coated Otters and Mugger Crocodiles thrive in Karnataka's first Ramsar Wetland located on which river?",
            "mcq_opts": ["River Cauvery (Ranganathittu)", "River Tungabhadra", "River Krishna", "River Bhima"],
            "mcq_ans": 0,
            "mcq_exp": "Ranganathittu Bird Sanctuary (Mandya, 2022) comprises six rocky islets on River Kaveri.",
            "pos_x": 28,
            "pos_y": 80,
        },
        {
            "id": "dolphin",
            "vault_id": "species_gangetic_dolphin",
            "name": "Gangetic River Dolphin",
            "scientific": "Platanista gangetica",
            "wiki_title": "South Asian river dolphin",
            "fallback": "https://upload.wikimedia.org/wikipedia/commons/e/eb/Susu_or_Ganges_River_Dolphin_%28Platanista_gangetica%29.jpg",
            "biome": "Wetlands / Ramsar",
            "is_karnataka": False,
            "habitat": "Vikramshila & Upper Ganga Ramsar",
            "iucn": "Endangered",
            "wpa": "Schedule I",
            "cites": "Appendix I",
            "pyq_tag": "UPSC Prelims 2020 · National Aquatic Animal",
            "badge_color": "#0284c7",
            "speech": "Splash! Under Project Dolphin, acoustic hydrophones map my echolocation clicks across Ganga & Brahmaputra meanders while protecting clean river flows.",
            "mcq_q": "Under the Wildlife (Protection) Act 1972 and 2009 notification, Gangetic River Dolphin holds which Schedule & national title?",
            "mcq_opts": [
                "Schedule I · National Aquatic Animal of India",
                "Schedule IV · State Reptile",
                "Schedule II · National Pelagic Mammal",
                "Vermin Category · Unprotected"
            ],
            "mcq_ans": 0,
            "mcq_exp": "Gangetic River Dolphin (Susu) is protected under WPA Schedule I and declared India's National Aquatic Animal (2009).",
            "pos_x": 54,
            "pos_y": 83,
        },
    ]

    for n in narrators:
        n["hd_image"] = media_verifier.fetch_wikipedia_hd_original(n["wiki_title"], n["fallback"])
    return narrators


def render_animated_wildlife_habitat_html(
    saved_vault_ids: Optional[set] = None,
    narrators_override: Optional[List[Dict[str, Any]]] = None,
) -> str:
    """Renders Biome-Switchable Animated Vector Habitat with Karnataka Layer, + Vault, Quick MCQ & Auto-Shorts."""
    narrators = narrators_override if narrators_override is not None else get_forest_narrators()
    narrators_json = json.dumps(narrators, ensure_ascii=False).replace("</", "<\\/")
    pre_saved = sorted(str(x) for x in (saved_vault_ids or set()))
    pre_saved_json = json.dumps(pre_saved)

    paw_uri = thematic_assets._svg_data_uri(thematic_assets._CURSOR_SVGS["wildlife_def"][0])
    leaf_uri = thematic_assets._svg_data_uri(thematic_assets._CURSOR_SVGS["wildlife_ptr"][0])

    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<style>
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0;
    padding: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: transparent;
    cursor: url("{paw_uri}") 14 14, auto;
    overflow: hidden;
  }}
  button, .animal-hotspot {{
    cursor: url("{leaf_uri}") 6 22, pointer;
  }}
  .habitat-wrap {{
    position: relative;
    width: 100%;
    height: 515px;
    border-radius: 16px;
    overflow: hidden;
    border: 2px solid #065f46;
    background: linear-gradient(180deg, #bae6fd 0%, #d1fae5 38%, #065f46 72%, #0284c7 84%, #0369a1 100%);
    box-shadow: 0 10px 28px rgba(6, 95, 70, 0.22);
    user-select: none;
    transition: background 0.45s ease;
  }}
  .habitat-wrap.biome-Himalayan {{ background: linear-gradient(180deg, #e0f2fe 0%, #bae6fd 42%, #475569 72%, #0284c7 88%, #0369a1 100%); border-color: #0369a1; }}
  .habitat-wrap.biome-Wetlands {{ background: linear-gradient(180deg, #ccfbf1 0%, #99f6e4 36%, #0f766e 66%, #0284c7 84%, #0369a1 100%); border-color: #0d9488; }}
  .habitat-wrap.biome-WesternGhats {{ background: linear-gradient(180deg, #dcfce7 0%, #86efac 36%, #14532d 72%, #047857 88%, #065f46 100%); border-color: #15803d; }}
  .habitat-wrap.biome-Grasslands {{ background: linear-gradient(180deg, #fef3c7 0%, #fde68a 42%, #b45309 74%, #92400e 92%, #78350f 100%); border-color: #d97706; }}

  svg.scene-bg {{
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
  }}

  @keyframes canopySway {{ 0%, 100% {{ transform: rotate(-1.6deg); }} 50% {{ transform: rotate(1.8deg); }} }}
  @keyframes mistDrift {{ 0%, 100% {{ transform: translateX(-16px); opacity: 0.45; }} 50% {{ transform: translateX(18px); opacity: 0.72; }} }}
  @keyframes fishLeap {{
    0%, 15% {{ transform: translate(0px, 28px) rotate(-28deg); opacity: 0; }}
    22% {{ opacity: 1; }}
    45% {{ transform: translate(42px, -36px) rotate(8deg); opacity: 1; }}
    68% {{ transform: translate(86px, 26px) rotate(42deg); opacity: 0.95; }}
    76%, 100% {{ transform: translate(92px, 34px) rotate(48deg); opacity: 0; }}
  }}
  @keyframes rippleExpand {{ 0% {{ transform: scale(0.5); opacity: 0.9; }} 100% {{ transform: scale(2.1); opacity: 0; }} }}
  @keyframes animalFloat {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-5px); }} }}
  @keyframes clickWaterRipple {{ 0% {{ transform: translate(-50%, -50%) scale(0.2); opacity: 0.95; }} 100% {{ transform: translate(-50%, -50%) scale(2.8); opacity: 0; }} }}

  .sway-tree {{ transform-origin: bottom center; animation: canopySway 5.5s ease-in-out infinite; }}
  .sway-tree-slow {{ transform-origin: bottom center; animation: canopySway 7.2s ease-in-out infinite reverse; }}
  .mist-band {{ animation: mistDrift 11s ease-in-out infinite; }}
  .jumping-fish {{ transform-origin: center; animation: fishLeap 5.2s cubic-bezier(.42,0,.58,1) infinite; }}
  .water-ripple {{ transform-box: fill-box; transform-origin: center; animation: rippleExpand 3s ease-out infinite; }}
  .water-ripple-2 {{ transform-box: fill-box; transform-origin: center; animation: rippleExpand 3s ease-out 1.5s infinite; }}

  /* Top Biome Filter & Utility Bar */
  .biome-toolbar {{
    position: absolute;
    top: 10px;
    left: 10px;
    right: 10px;
    z-index: 30;
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    align-items: center;
    justify-content: space-between;
    pointer-events: auto;
  }}
  .biome-pills {{
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
    align-items: center;
  }}
  .b-btn {{
    background: rgba(15, 23, 42, 0.80);
    backdrop-filter: blur(6px);
    color: #f8fafc;
    border: 1px solid rgba(255,255,255,0.28);
    border-radius: 999px;
    padding: 4px 10px;
    font-size: 11px;
    font-weight: 700;
    transition: all 0.16s ease;
  }}
  .b-btn.active {{
    background: #10b981;
    color: #022c22;
    border-color: #6ee7b7;
  }}
  .b-btn.ka.active {{
    background: #f59e0b;
    color: #0f172a;
    border-color: #fde047;
  }}
  .b-btn.shorts.active {{
    background: #ef4444;
    color: #ffffff;
    border-color: #fca5a5;
  }}

  /* Animal Nodes */
  .animal-hotspot {{
    position: absolute;
    transform: translate(-50%, -50%);
    z-index: 25;
    display: flex;
    flex-direction: column;
    align-items: center;
    transition: all 0.25s ease;
  }}
  .animal-hotspot.dimmed {{ opacity: 0.24; transform: translate(-50%, -50%) scale(0.84); }}
  .animal-hotspot:hover {{ transform: translate(-50%, -55%) scale(1.1); z-index: 40; opacity: 1; }}
  .animal-avatar {{
    width: 56px;
    height: 56px;
    border-radius: 50%;
    border: 3px solid #ffffff;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.35), 0 0 0 3px rgba(52, 211, 153, 0.55);
    overflow: hidden;
    background: #064e3b;
    animation: animalFloat 4s ease-in-out infinite;
  }}
  .animal-hotspot.active .animal-avatar {{
    border-color: #fde047;
    box-shadow: 0 0 0 4px rgba(250, 204, 21, 0.72), 0 8px 20px rgba(0,0,0,0.45);
  }}
  .animal-hotspot.ka-highlight .animal-avatar {{
    box-shadow: 0 0 0 4px #f59e0b, 0 8px 20px rgba(0,0,0,0.45);
  }}
  .animal-avatar img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    image-rendering: -webkit-optimize-contrast;
    display: block;
  }}
  .animal-tag {{
    margin-top: 3px;
    background: rgba(15, 23, 42, 0.90);
    color: #ffffff;
    padding: 2px 7px;
    border-radius: 999px;
    font-size: 10.5px;
    font-weight: 800;
    white-space: nowrap;
    border: 1px solid rgba(255,255,255,0.28);
  }}

  /* Rich Speech Bubble Popup with + Vault & Quick MCQ Buttons */
  .speech-bubble {{
    position: absolute;
    right: 12px;
    bottom: 12px;
    width: min(475px, calc(100% - 24px));
    z-index: 55;
    background: rgba(255, 255, 255, 0.97);
    backdrop-filter: blur(8px);
    border-radius: 16px;
    padding: 12px 14px;
    border: 2px solid #10b981;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.30);
    display: flex;
    gap: 12px;
    align-items: flex-start;
  }}
  .sb-photo {{
    width: 96px;
    height: 96px;
    border-radius: 12px;
    object-fit: contain;
    background: #0f172a;
    image-rendering: -webkit-optimize-contrast;
    flex-shrink: 0;
    border: 2px solid #e2e8f0;
  }}
  .sb-body {{ min-width: 0; flex: 1; }}
  .sb-name {{ font-size: 13.5px; font-weight: 900; color: #064e3b; margin: 0 0 3px 0; }}
  .sb-badges {{ display: flex; flex-wrap: wrap; gap: 4px; margin-bottom: 5px; }}
  .sb-pill {{ font-size: 10px; font-weight: 800; padding: 2px 7px; border-radius: 999px; color: #ffffff; }}
  .sb-pill.light {{ background: #ecfdf5; color: #065f46; border: 1px solid #a7f3d0; }}
  .sb-pill.pyq {{ background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }}
  .sb-quote {{ font-size: 12px; line-height: 1.42; color: #1e293b; margin: 0 0 7px 0; }}
  .sb-actions {{ display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }}
  .sb-act-btn {{
    border: 1px solid #cbd5e1;
    border-radius: 999px;
    padding: 4px 10px;
    font-size: 11px;
    font-weight: 800;
    background: #f8fafc;
    color: #0f172a;
  }}
  .sb-act-btn.saved {{ background: #eef2ff; color: #3730a3; border-color: #818cf8; }}
  .sb-act-btn.mcq {{ background: #dbeafe; color: #1e40af; border-color: #60a5fa; }}

  .mcq-drawer {{
    margin-top: 7px;
    background: #eff6ff;
    border-left: 3px solid #2563eb;
    border-radius: 8px;
    padding: 8px 10px;
    font-size: 11.5px;
    color: #0f172a;
  }}
  .mcq-opt {{
    display: block;
    width: 100%;
    text-align: left;
    margin-top: 4px;
    padding: 4px 8px;
    border-radius: 6px;
    border: 1px solid #cbd5e1;
    background: #ffffff;
    font-size: 11px;
    font-weight: 600;
    color: #1e293b;
  }}
  .mcq-opt.ok {{ background: #dcfce7; border-color: #16a34a; color: #14532d; }}
  .mcq-opt.bad {{ background: #fee2e2; border-color: #dc2626; color: #7f1d1d; }}

  .water-burst {{
    position: fixed;
    width: 26px;
    height: 26px;
    border-radius: 50%;
    border: 2.5px solid #6ee7b7;
    pointer-events: none;
    z-index: 999;
    animation: clickWaterRipple 0.6s ease-out forwards;
  }}

  @media (max-width: 640px) {{
    .habitat-wrap {{ height: 550px; }}
    .animal-avatar {{ width: 44px; height: 44px; }}
    .animal-tag {{ font-size: 9px; padding: 1.5px 5px; }}
    .speech-bubble {{ width: calc(100% - 16px); right: 8px; bottom: 8px; padding: 9px 10px; }}
    .sb-photo {{ width: 62px; height: 62px; }}
    .sb-quote {{ font-size: 11px; }}
  }}
</style>
</head>
<body>
<div class="habitat-wrap" id="habitatWrap">
  <div class="biome-toolbar">
    <div class="biome-pills">
      <button class="b-btn active" id="b-all" onclick="setBiome('All')">🌿 All Biomes</button>
      <button class="b-btn" id="b-Himalayan" onclick="setBiome('Himalayan')">⛰️ Himalayan</button>
      <button class="b-btn" id="b-Wetlands" onclick="setBiome('Wetlands / Ramsar')">🦩 Wetlands / Ramsar</button>
      <button class="b-btn" id="b-WesternGhats" onclick="setBiome('Western Ghats')">🌳 Western Ghats</button>
      <button class="b-btn" id="b-Grasslands" onclick="setBiome('Grasslands & Desert')">🏜️ Grasslands & Desert</button>
    </div>
    <div class="biome-pills">
      <button class="b-btn ka" id="b-ka" onclick="toggleKarnatakaLayer()">🟡 Karnataka Protected</button>
      <button class="b-btn shorts" id="b-auto" onclick="toggleAutoPlay()">▶ Auto-Slide</button>
    </div>
  </div>

  <!-- Layered Animated SVG Scene -->
  <svg class="scene-bg" viewBox="0 0 1200 500" preserveAspectRatio="xMidYMid slice">
    <defs>
      <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#bae6fd" stop-opacity="0.7"/>
        <stop offset="100%" stop-color="#86efac" stop-opacity="0.25"/>
      </linearGradient>
      <linearGradient id="riverGrad" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0%" stop-color="#0369a1"/>
        <stop offset="50%" stop-color="#0284c7"/>
        <stop offset="100%" stop-color="#0ea5e9"/>
      </linearGradient>
    </defs>

    <rect width="1200" height="390" fill="url(#skyGrad)"/>
    <circle cx="980" cy="78" r="38" fill="#fde047" opacity="0.88"/>
    <circle cx="980" cy="78" r="60" fill="#fef08a" opacity="0.26"/>

    <!-- Himalayan Peaks & Desert Dunes / Ghats Ridges -->
    <polygon points="0,330 140,105 290,285 410,155 560,330" fill="#475569" opacity="0.92"/>
    <polygon points="140,105 102,170 135,160 155,175 182,155" fill="#f8fafc"/>
    <polygon points="480,340 720,175 940,305 1120,185 1220,340" fill="#14532d" opacity="0.58"/>

    <g class="mist-band">
      <ellipse cx="260" cy="145" rx="95" ry="18" fill="#ffffff" opacity="0.48"/>
      <ellipse cx="780" cy="115" rx="115" ry="16" fill="#ffffff" opacity="0.42"/>
    </g>

    <path d="M0 322 Q280 245 600 315 T1200 295 L1200 400 L0 400 Z" fill="#15803d" opacity="0.88"/>
    <path d="M0 348 Q360 285 720 340 T1200 330 L1200 415 L0 415 Z" fill="#166534" opacity="0.9"/>

    <g class="sway-tree">
      <rect x="330" y="210" width="14" height="115" fill="#78350f"/>
      <circle cx="337" cy="195" r="46" fill="#16a34a"/>
      <circle cx="305" cy="215" r="34" fill="#15803d"/>
      <circle cx="368" cy="212" r="36" fill="#22c55e"/>
    </g>
    <g class="sway-tree-slow">
      <rect x="650" y="200" width="16" height="130" fill="#713f12"/>
      <circle cx="658" cy="182" r="52" fill="#15803d"/>
      <circle cx="620" cy="205" r="36" fill="#166534"/>
      <circle cx="696" cy="200" r="38" fill="#16a34a"/>
    </g>
    <g class="sway-tree">
      <rect x="1030" y="218" width="14" height="110" fill="#78350f"/>
      <circle cx="1037" cy="202" r="42" fill="#22c55e"/>
      <circle cx="1008" cy="218" r="32" fill="#15803d"/>
    </g>

    <!-- Flowing River + Water Ripples + Jumping Fish -->
    <path d="M0 385 Q300 365 600 390 T1200 382 L1200 515 L0 515 Z" fill="url(#riverGrad)"/>
    <ellipse cx="430" cy="435" rx="44" ry="8" fill="none" stroke="#bae6fd" stroke-width="2" class="water-ripple"/>
    <ellipse cx="520" cy="442" rx="34" ry="7" fill="none" stroke="#e0f2fe" stroke-width="2" class="water-ripple-2"/>

    <g class="jumping-fish" transform="translate(390, 420)">
      <ellipse cx="0" cy="0" rx="14" ry="6.5" fill="#fde047" stroke="#f59e0b" stroke-width="1.5"/>
      <polygon points="-13,0 -22,-6 -22,6" fill="#fb923c"/>
      <circle cx="7" cy="-1.5" r="1.5" fill="#0f172a"/>
    </g>
  </svg>

  <div id="hotspotsLayer"></div>

  <div class="speech-bubble" id="speechBubble">
    <img id="sbPhoto" class="sb-photo" src="" alt="" />
    <div class="sb-body">
      <div class="sb-name" id="sbName"></div>
      <div class="sb-badges" id="sbBadges"></div>
      <p class="sb-quote" id="sbQuote"></p>
      <div class="sb-actions">
        <button class="sb-act-btn" id="btnCanvasVault" onclick="toggleCanvasVault()">🔖 + Vault</button>
        <button class="sb-act-btn mcq" onclick="toggleCanvasMcq()">⚡ Quick MCQ</button>
        <span id="vaultMiniStatus" style="font-size:10.5px;font-weight:700;color:#475569;"></span>
      </div>
      <div id="canvasMcqDrawer" style="display:none;" class="mcq-drawer"></div>
    </div>
  </div>
</div>

<script>
  var narrators = {narrators_json};
  var activeId = narrators[0].id;
  var activeBiome = "All";
  var kaOnly = false;
  var autoTimer = null;
  var showMcq = false;
  var preSaved = {pre_saved_json};
  var localVault = [];
  try {{ localVault = JSON.parse(localStorage.getItem("yt_wildlife_vault") || "[]"); }} catch (e) {{}}
  preSaved.forEach(function(sid) {{
    var hit = narrators.find(function(n) {{ return (n.vault_id || ("species_" + n.id)) === sid || n.id === sid; }});
    if (hit && localVault.indexOf(hit.id) === -1) {{
      localVault.push(hit.id);
    }}
  }});

  var layer = document.getElementById("hotspotsLayer");

  function getActiveNarrator() {{
    return narrators.find(function(x) {{ return x.id === activeId; }}) || narrators[0];
  }}

  function renderBubble(n) {{
    activeId = n.id;
    showMcq = false;
    document.getElementById("canvasMcqDrawer").style.display = "none";
    document.getElementById("sbPhoto").src = n.hd_image;
    document.getElementById("sbName").textContent = n.name + " (" + n.scientific + ") says:";
    document.getElementById("sbBadges").innerHTML =
      "<span class='sb-pill' style='background:" + n.badge_color + ";'>IUCN: " + n.iucn + "</span>" +
      "<span class='sb-pill light'>WPA: " + n.wpa + "</span>" +
      "<span class='sb-pill pyq'>" + n.pyq_tag + "</span>";
    document.getElementById("sbQuote").textContent = "“" + n.speech + "”";
    updateVaultBtn(n.id);
    refreshHotspotClasses();
  }}

  function updateVaultBtn(id) {{
    var saved = localVault.indexOf(id) !== -1;
    var btn = document.getElementById("btnCanvasVault");
    btn.textContent = saved ? "✅ In Canvas Vault" : "🔖 + Vault";
    btn.classList.toggle("saved", saved);
    document.getElementById("vaultMiniStatus").textContent = localVault.length ? ("Saved: " + localVault.length) : "";
  }}

  function toggleCanvasVault() {{
    var n = getActiveNarrator();
    var idx = localVault.indexOf(n.id);
    var op = "add";
    if (idx === -1) localVault.push(n.id);
    else {{ localVault.splice(idx, 1); op = "del"; }}
    try {{ localStorage.setItem("yt_wildlife_vault", JSON.stringify(localVault)); }} catch (e) {{}}
    try {{
      var vid = n.vault_id || ("species_" + n.id);
      if (window.parent && window.parent !== window) {{
        window.parent.postMessage({{ type: "yt_vault_op", id: vid, op: op }}, "*");
      }}
    }} catch (e) {{}}
    updateVaultBtn(n.id);
  }}

  function toggleCanvasMcq() {{
    showMcq = !showMcq;
    var drawer = document.getElementById("canvasMcqDrawer");
    if (!showMcq) {{ drawer.style.display = "none"; return; }}
    var n = getActiveNarrator();
    var optsHtml = n.mcq_opts.map(function(op, i) {{
      return "<button class='mcq-opt' onclick='answerCanvasMcq(" + i + ", this)'>" + op + "</button>";
    }}).join("");
    drawer.innerHTML = "<b>⚡ " + n.mcq_q + "</b>" + optsHtml + "<div id='mcqExpBox' style='margin-top:5px;font-weight:700;'></div>";
    drawer.style.display = "block";
  }}

  function answerCanvasMcq(idx, btnEl) {{
    var n = getActiveNarrator();
    var exp = document.getElementById("mcqExpBox");
    var isOk = idx === n.mcq_ans;
    btnEl.classList.add(isOk ? "ok" : "bad");
    exp.style.color = isOk ? "#15803d" : "#b91c1c";
    exp.textContent = (isOk ? "✅ Spot On! " : "❌ Correct: " + n.mcq_opts[n.mcq_ans] + " — ") + n.mcq_exp;
  }}

  function refreshHotspotClasses() {{
    document.querySelectorAll(".animal-hotspot").forEach(function(el) {{
      var n = narrators.find(function(x) {{ return x.id === el.dataset.id; }});
      var biomeMatch = (activeBiome === "All" || n.biome === activeBiome);
      var kaMatch = (!kaOnly || n.is_karnataka);
      el.classList.toggle("active", el.dataset.id === activeId);
      el.classList.toggle("dimmed", !(biomeMatch && kaMatch));
      el.classList.toggle("ka-highlight", kaOnly && n.is_karnataka);
    }});
  }}

  function setBiome(biomeName) {{
    activeBiome = biomeName;
    var wrap = document.getElementById("habitatWrap");
    wrap.classList.remove("biome-Himalayan", "biome-Wetlands", "biome-WesternGhats", "biome-Grasslands");
    if (biomeName === "Himalayan") wrap.classList.add("biome-Himalayan");
    else if (biomeName === "Wetlands / Ramsar") wrap.classList.add("biome-Wetlands");
    else if (biomeName === "Western Ghats") wrap.classList.add("biome-WesternGhats");
    else if (biomeName === "Grasslands & Desert") wrap.classList.add("biome-Grasslands");

    ["b-all", "b-Himalayan", "b-Wetlands", "b-WesternGhats", "b-Grasslands"].forEach(function(id) {{
      document.getElementById(id).classList.remove("active");
    }});
    var mapBtnId = biomeName === "All" ? "b-all" : (biomeName === "Wetlands / Ramsar" ? "b-Wetlands" : (biomeName === "Western Ghats" ? "b-WesternGhats" : (biomeName === "Grasslands & Desert" ? "b-Grasslands" : "b-Himalayan")));
    document.getElementById(mapBtnId).classList.add("active");

    var firstMatch = narrators.find(function(n) {{ return (activeBiome === "All" || n.biome === activeBiome) && (!kaOnly || n.is_karnataka); }});
    if (firstMatch) renderBubble(firstMatch);
    else refreshHotspotClasses();
  }}

  function toggleKarnatakaLayer() {{
    kaOnly = !kaOnly;
    document.getElementById("b-ka").classList.toggle("active", kaOnly);
    var firstMatch = narrators.find(function(n) {{ return (activeBiome === "All" || n.biome === activeBiome) && (!kaOnly || n.is_karnataka); }});
    if (firstMatch) renderBubble(firstMatch);
    else refreshHotspotClasses();
  }}

  function toggleAutoPlay() {{
    var btn = document.getElementById("b-auto");
    if (autoTimer) {{
      clearInterval(autoTimer);
      autoTimer = null;
      btn.classList.remove("active");
      btn.textContent = "▶ Auto-Slide";
    }} else {{
      btn.classList.add("active");
      btn.textContent = "⏸ Playing Shorts";
      autoTimer = setInterval(function() {{
        var pool = narrators.filter(function(n) {{ return (activeBiome === "All" || n.biome === activeBiome) && (!kaOnly || n.is_karnataka); }});
        if (!pool.length) pool = narrators;
        var cur = pool.findIndex(function(x) {{ return x.id === activeId; }});
        renderBubble(pool[(cur + 1) % pool.length]);
      }}, 4500);
    }}
  }}

  narrators.forEach(function(n, idx) {{
    var node = document.createElement("div");
    node.className = "animal-hotspot" + (idx === 0 ? " active" : "");
    node.dataset.id = n.id;
    node.style.left = n.pos_x + "%";
    node.style.top = n.pos_y + "%";
    node.innerHTML =
      "<div class='animal-avatar'><img src='" + n.hd_image + "' alt='" + n.name + "'/></div>" +
      "<div class='animal-tag'>" + n.name + "</div>";
    node.addEventListener("mouseenter", function() {{ renderBubble(n); }});
    node.addEventListener("click", function() {{ renderBubble(n); }});
    layer.appendChild(node);
  }});

  renderBubble(narrators[0]);

  document.getElementById("habitatWrap").addEventListener("pointerdown", function(ev) {{
    var b = document.createElement("div");
    b.className = "water-burst";
    b.style.left = ev.clientX + "px";
    b.style.top = ev.clientY + "px";
    document.body.appendChild(b);
    setTimeout(function() {{ if (b.parentNode) b.parentNode.removeChild(b); }}, 620);
  }});
</script>
</body>
</html>"""
    return html
