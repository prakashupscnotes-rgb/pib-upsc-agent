"""
Thematic Vector Icons, Tab-Specific Custom SVG Cursors & Interactive Click Feedback FX
for the "You to Upsc" Exam Portal.
"""

import os
import json
import urllib.parse


def _svg_data_uri(svg: str) -> str:
    clean = " ".join(svg.strip().split())
    return "data:image/svg+xml," + urllib.parse.quote(clean, safe="")


# ---------------------------------------------------------------------------
# 1. Real Thematic SVG Icons for Story Rings & Tab Headers
# ---------------------------------------------------------------------------
_THEMATIC_RAW_SVGS = {
    # All Feed: Golden National Wire Crest / Herald Torch
    "all": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#0f172a"/>
      <rect x="9" y="10" width="18" height="16" rx="2.5" fill="#ffffff" stroke="#f59e0b" stroke-width="1.5"/>
      <rect x="11.5" y="13" width="7" height="5.5" rx="1" fill="#ef4444"/>
      <line x1="20.5" y1="14" x2="24.5" y2="14" stroke="#0f172a" stroke-width="1.6"/>
      <line x1="20.5" y1="17" x2="24.5" y2="17" stroke="#475569" stroke-width="1.4"/>
      <line x1="11.5" y1="21" x2="24.5" y2="21" stroke="#334155" stroke-width="1.5"/>
      <line x1="11.5" y1="23.5" x2="22" y2="23.5" stroke="#64748b" stroke-width="1.3"/>
    </svg>""",

    # Polity: Indian Ashoka Chakra & Constitution Tome Emblem
    "polity": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#fffbeb"/>
      <path d="M9 11 C9 9.5 11 8.5 18 8.5 C25 8.5 27 9.5 27 11 L27 25 C27 26.2 25 27 18 27 C11 27 9 26.2 9 25 Z" fill="#1e3a8a" stroke="#b45309" stroke-width="1.5"/>
      <circle cx="18" cy="17.5" r="5.4" fill="none" stroke="#f59e0b" stroke-width="1.4"/>
      <circle cx="18" cy="17.5" r="1.4" fill="#f59e0b"/>
      <path d="M18 12.1 V22.9 M12.6 17.5 H23.4 M14.2 13.7 L21.8 21.3 M21.8 13.7 L14.2 21.3" stroke="#f59e0b" stroke-width="0.9"/>
      <rect x="13" y="27.2" width="10" height="2" rx="1" fill="#b45309"/>
    </svg>""",

    # Science & Tech: Indian Agni / ISRO Launch Vehicle with Tricolour Exhaust
    "scitech": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#0f172a"/>
      <path d="M18 5 L21.5 12 L21.5 23 L14.5 23 L14.5 12 Z" fill="#f8fafc" stroke="#38bdf8" stroke-width="1.1"/>
      <path d="M18 5 L21 10.5 H15 Z" fill="#f97316"/>
      <circle cx="18" cy="15" r="2.2" fill="#0284c7" stroke="#ffffff" stroke-width="0.9"/>
      <path d="M14.5 19 L11 24 L14.5 23 Z" fill="#16a34a"/>
      <path d="M21.5 19 L25 24 L21.5 23 Z" fill="#f97316"/>
      <path d="M15.8 23.5 L18 31 L20.2 23.5 Z" fill="#f59e0b"/>
      <path d="M16.8 23.5 L18 28.5 L19.2 23.5 Z" fill="#ef4444"/>
    </svg>""",

    # World: United Nations (UN) Olive Wreath & Globe Emblem
    "world": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#0369a1"/>
      <circle cx="18" cy="17" r="7.5" fill="#e0f2fe" stroke="#ffffff" stroke-width="1.2"/>
      <ellipse cx="18" cy="17" rx="3.5" ry="7.5" fill="none" stroke="#0284c7" stroke-width="1"/>
      <line x1="10.5" y1="17" x2="25.5" y2="17" stroke="#0284c7" stroke-width="1"/>
      <line x1="12" y1="13.5" x2="24" y2="13.5" stroke="#0284c7" stroke-width="0.9"/>
      <line x1="12" y1="20.5" x2="24" y2="20.5" stroke="#0284c7" stroke-width="0.9"/>
      <path d="M9.5 12 C7.5 18 9.5 25.5 17 27.5" fill="none" stroke="#fde047" stroke-width="1.7" stroke-linecap="round"/>
      <path d="M26.5 12 C28.5 18 26.5 25.5 19 27.5" fill="none" stroke="#fde047" stroke-width="1.7" stroke-linecap="round"/>
    </svg>""",

    # Wildlife: Conservation Bengal Tiger & Lush Forest Leaf Crest
    "wildlife": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#065f46"/>
      <path d="M11 13 L13 9 L16 12 L20 12 L23 9 L25 13 C26.5 16 26 22 22 25 C20 26.5 16 26.5 14 25 C10 22 9.5 16 11 13 Z" fill="#f97316" stroke="#111827" stroke-width="1.1"/>
      <path d="M12.5 15 L15 16 M23.5 15 L21 16 M18 12.5 V15" stroke="#111827" stroke-width="1.4" stroke-linecap="round"/>
      <circle cx="15" cy="18" r="1.1" fill="#111827"/>
      <circle cx="21" cy="18" r="1.1" fill="#111827"/>
      <path d="M16 21.5 H20 L18 23.5 Z" fill="#fef3c7"/>
    </svg>""",

    # Karnataka KEA: Golden Vidhana Soudha Dome & Laurel Seal
    "kea": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#fef3c7"/>
      <rect x="8" y="23" width="20" height="4" rx="1" fill="#b45309"/>
      <rect x="10" y="17" width="16" height="6" fill="#d97706"/>
      <path d="M12 17 C12 12 24 12 24 17 Z" fill="#f59e0b" stroke="#92400e" stroke-width="1.2"/>
      <line x1="18" y1="8.5" x2="18" y2="12.5" stroke="#991b1b" stroke-width="1.8"/>
      <circle cx="18" cy="8.5" r="1.3" fill="#dc2626"/>
      <path d="M12 19 H14 M17 19 H19 M22 19 H24" stroke="#fffbeb" stroke-width="1.3"/>
    </svg>""",

    # Maps / Atlas (Ramsar Wetlands): Wetland Lotus & Location Pin Emblem
    "maps": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#ecfeff"/>
      <path d="M18 7 C13 7 10 10.8 10 15.2 C10 21.2 18 28.5 18 28.5 C18 28.5 26 21.2 26 15.2 C26 10.8 23 7 18 7 Z" fill="#0d9488" stroke="#0f172a" stroke-width="1.2"/>
      <circle cx="18" cy="15" r="3.4" fill="#ffffff"/>
      <path d="M9 28.5 Q13.5 26.5 18 28.5 Q22.5 30.5 27 28.5" fill="none" stroke="#0284c7" stroke-width="1.6" stroke-linecap="round"/>
    </svg>""",

    # Static Core: Classical Pillars & Constitutional Manuscript Emblem
    "static": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#fef2f2"/>
      <path d="M9 14 L18 8.5 L27 14 Z" fill="#991b1b"/>
      <rect x="11" y="15" width="2.6" height="10" fill="#1e293b"/>
      <rect x="16.7" y="15" width="2.6" height="10" fill="#1e293b"/>
      <rect x="22.4" y="15" width="2.6" height="10" fill="#1e293b"/>
      <rect x="9" y="25.5" width="18" height="2.6" rx="1" fill="#b45309"/>
    </svg>""",

    # GS Vault: Brass Archival Padlock & Ribbon Bookmark
    "vault": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#eef2ff"/>
      <path d="M13 16 V13 C13 10.2 15.2 8.5 18 8.5 C20.8 8.5 23 10.2 23 13 V16" fill="none" stroke="#3730a3" stroke-width="2.2"/>
      <rect x="10.5" y="16" width="15" height="11.5" rx="2.5" fill="#4f46e5" stroke="#1e1b4b" stroke-width="1.2"/>
      <circle cx="18" cy="21" r="1.8" fill="#fde047"/>
      <line x1="18" y1="22.5" x2="18" y2="25" stroke="#fde047" stroke-width="1.6"/>
    </svg>""",

    # Practice Quiz: OMR Checklist & Fountain Pen Nib
    "quiz": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#f0fdf4"/>
      <rect x="10" y="9" width="16" height="18" rx="2.5" fill="#ffffff" stroke="#16a34a" stroke-width="1.5"/>
      <path d="M13.5 15 L15.5 17 L19.5 13" fill="none" stroke="#16a34a" stroke-width="1.8" stroke-linecap="round"/>
      <line x1="21" y1="15.5" x2="23.5" y2="15.5" stroke="#334155" stroke-width="1.4"/>
      <circle cx="15" cy="21.5" r="1.8" fill="#f59e0b"/>
      <line x1="19" y1="21.5" x2="23.5" y2="21.5" stroke="#334155" stroke-width="1.4"/>
    </svg>""",

    # Ops: Shield Circuit Inspector
    "ops": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#f1f5f9"/>
      <path d="M18 8 L26 11.5 V18.5 C26 23.8 22.4 27 18 28.5 C13.6 27 10 23.8 10 18.5 V11.5 Z" fill="#0f172a" stroke="#0284c7" stroke-width="1.4"/>
      <path d="M14.5 18.5 L17 21 L22 15.5" fill="none" stroke="#22c55e" stroke-width="2" stroke-linecap="round"/>
    </svg>""",

    # CA Static Recall: Brain Spark + Open Reference Book
    "recall": """<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 36 36">
      <circle cx="18" cy="18" r="16" fill="#faf5ff"/>
      <circle cx="18" cy="15.5" r="6.5" fill="#7e22ce" stroke="#4c1d95" stroke-width="1.3"/>
      <path d="M18 11 V14.5 L20.5 16" fill="none" stroke="#fde047" stroke-width="1.7" stroke-linecap="round"/>
      <rect x="11" y="23.5" width="14" height="4.5" rx="1.5" fill="#a855f7" stroke="#581c87" stroke-width="1.1"/>
      <line x1="18" y1="23.5" x2="18" y2="28" stroke="#fef08a" stroke-width="1.4"/>
    </svg>""",
}


def get_story_icon_uri(key: str) -> str:
    return _svg_data_uri(_THEMATIC_RAW_SVGS.get(key, _THEMATIC_RAW_SVGS["all"]))


def get_tab_banner_svg(key: str, size: int = 38) -> str:
    raw = _THEMATIC_RAW_SVGS.get(key, _THEMATIC_RAW_SVGS["all"])
    return raw.replace('width="36" height="36"', f'width="{size}" height="{size}"')


# High-Detail Transparent Cutout Artworks for Zepto-Style Subject Cards (64x64)
_ZEPTO_CARD_ART_SVGS = {
    # All Feed: Crisp Folded Broadsheet Newspaper + Live Pulse Badge
    "all": """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
      <rect x="13" y="13" width="42" height="42" rx="6" fill="#cbd5e1" transform="rotate(-6 34 34)"/>
      <rect x="10" y="10" width="43" height="44" rx="6" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>
      <rect x="14" y="14" width="35" height="8" rx="2.5" fill="#dc2626"/>
      <circle cx="19" cy="18" r="2.2" fill="#fde047"/>
      <rect x="23" y="16.5" width="21" height="3" rx="1" fill="#ffffff"/>
      <rect x="14" y="25" width="16" height="14" rx="2.5" fill="#2563eb"/>
      <path d="M16 36 L21 30 L25 34 L28 31 L29 36 Z" fill="#93c5fd"/>
      <rect x="33" y="26" width="15" height="3" rx="1.2" fill="#0f172a"/>
      <rect x="33" y="31" width="15" height="2.6" rx="1.2" fill="#475569"/>
      <rect x="33" y="36" width="11" height="2.6" rx="1.2" fill="#64748b"/>
      <rect x="14" y="42" width="34" height="3" rx="1.2" fill="#334155"/>
      <rect x="14" y="47" width="26" height="3" rx="1.2" fill="#64748b"/>
    </svg>""",

    # Polity: Indian Parliament Rotunda & Golden Constitution Tome
    "polity": """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
      <path d="M10 26 C10 15 54 15 54 26 Z" fill="#f59e0b" stroke="#78350f" stroke-width="1.8"/>
      <rect x="28" y="10" width="8" height="6" rx="2" fill="#b45309"/>
      <line x1="32" y1="6" x2="32" y2="11" stroke="#dc2626" stroke-width="2" stroke-linecap="round"/>
      <rect x="8" y="26" width="48" height="5" rx="1.5" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>
      <rect x="12" y="31" width="40" height="17" fill="#fffbeb" stroke="#92400e" stroke-width="1.4"/>
      <g fill="#d97706">
        <rect x="15" y="31" width="4" height="17"/><rect x="22" y="31" width="4" height="17"/>
        <rect x="30" y="31" width="4" height="17"/><rect x="38" y="31" width="4" height="17"/>
        <rect x="45" y="31" width="4" height="17"/>
      </g>
      <rect x="7" y="48" width="50" height="5" rx="2" fill="#b45309"/>
      <rect x="36" y="36" width="21" height="21" rx="3" fill="#1e3a8a" stroke="#f59e0b" stroke-width="1.6"/>
      <circle cx="46.5" cy="46.5" r="5" fill="none" stroke="#f59e0b" stroke-width="1.4"/>
      <circle cx="46.5" cy="46.5" r="1.4" fill="#f59e0b"/>
    </svg>""",

    # Sci & Tech: ISRO Tricolour Launch Rocket & Solar Satellite
    "scitech": """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
      <path d="M24 7 L31 19 V41 H17 V19 Z" fill="#f8fafc" stroke="#0284c7" stroke-width="1.8"/>
      <path d="M24 7 L30 16 H18 Z" fill="#f97316"/>
      <circle cx="24" cy="24" r="3.6" fill="#0ea5e9" stroke="#ffffff" stroke-width="1.4"/>
      <path d="M17 31 L10 41 L17 40 Z" fill="#16a34a" stroke="#14532d" stroke-width="1"/>
      <path d="M31 31 L38 41 L31 40 Z" fill="#f97316" stroke="#9a3412" stroke-width="1"/>
      <path d="M19.5 41.5 L24 56 L28.5 41.5 Z" fill="#f59e0b"/>
      <path d="M21.5 41.5 L24 51 L26.5 41.5 Z" fill="#ef4444"/>
      <g transform="rotate(-24 47 23)">
        <rect x="43" y="18" width="8" height="10" rx="2" fill="#eab308" stroke="#0f172a" stroke-width="1.4"/>
        <rect x="33" y="20" width="9" height="6" rx="1" fill="#0284c7" stroke="#0f172a" stroke-width="1.2"/>
        <rect x="52" y="20" width="9" height="6" rx="1" fill="#0284c7" stroke="#0f172a" stroke-width="1.2"/>
      </g>
    </svg>""",

    # World Affairs: 3D Earth Globe & Golden UN Olive Wreath
    "world": """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
      <circle cx="32" cy="30" r="19" fill="#0284c7" stroke="#0f172a" stroke-width="1.8"/>
      <path d="M22 16 C27 18 28 24 23 27 C19 29 17 24 19 19 Z" fill="#4ade80"/>
      <path d="M35 15 C42 17 46 25 41 31 C37 35 32 31 34 24 Z" fill="#4ade80"/>
      <path d="M25 33 C31 35 33 43 27 46 C23 47 21 40 23 35 Z" fill="#22c55e"/>
      <ellipse cx="32" cy="30" rx="19" ry="7" fill="none" stroke="rgba(255,255,255,0.45)" stroke-width="1.2"/>
      <ellipse cx="32" cy="30" rx="8" ry="19" fill="none" stroke="rgba(255,255,255,0.45)" stroke-width="1.2"/>
      <path d="M12 20 C6 31 11 47 27 54" fill="none" stroke="#f59e0b" stroke-width="3.2" stroke-linecap="round"/>
      <path d="M52 20 C58 31 53 47 37 54" fill="none" stroke="#f59e0b" stroke-width="3.2" stroke-linecap="round"/>
    </svg>""",

    # Wildlife: Bengal Tiger & Lush Forest Canopy
    "wildlife": """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
      <path d="M11 46 C6 33 12 21 22 18 C17 28 19 38 24 46 Z" fill="#16a34a"/>
      <path d="M53 46 C58 33 52 21 42 18 C47 28 45 38 40 46 Z" fill="#15803d"/>
      <path d="M17 20 L21 12 L27 17 H37 L43 12 L47 20 C51 28 50 43 41 50 C36 53 28 53 23 50 C14 43 13 28 17 20 Z" fill="#f97316" stroke="#111827" stroke-width="2"/>
      <ellipse cx="32" cy="41" rx="9" ry="7" fill="#fef3c7"/>
      <path d="M20 27 L26 29 M44 27 L38 29 M32 18 V24 M19 34 L24 35 M45 34 L40 35" stroke="#111827" stroke-width="2.2" stroke-linecap="round"/>
      <circle cx="25.5" cy="31" r="2.2" fill="#111827"/><circle cx="38.5" cy="31" r="2.2" fill="#111827"/>
      <path d="M29 38 H35 L32 42 Z" fill="#db2777"/>
    </svg>""",

    # Karnataka KEA: Golden Vidhana Soudha & Red-Yellow State Sash
    "kea": """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
      <rect x="8" y="45" width="48" height="8" rx="2" fill="#dc2626"/>
      <rect x="8" y="41" width="48" height="5" rx="1" fill="#facc15"/>
      <path d="M22 26 C22 15 42 15 42 26 Z" fill="#f59e0b" stroke="#78350f" stroke-width="1.6"/>
      <circle cx="32" cy="11" r="2.4" fill="#dc2626"/>
      <line x1="32" y1="11" x2="32" y2="17" stroke="#78350f" stroke-width="2"/>
      <rect x="12" y="26" width="40" height="15" rx="1.5" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
      <path d="M13 26 C13 21 21 21 21 26 Z" fill="#fbbf24" stroke="#92400e" stroke-width="1.2"/>
      <path d="M43 26 C43 21 51 21 51 26 Z" fill="#fbbf24" stroke="#92400e" stroke-width="1.2"/>
      <g fill="#b45309">
        <rect x="16" y="30" width="4" height="7" rx="1"/><rect x="24" y="30" width="4" height="7" rx="1"/>
        <rect x="30" y="29" width="4" height="9" rx="1"/><rect x="36" y="30" width="4" height="7" rx="1"/>
        <rect x="44" y="30" width="4" height="7" rx="1"/>
      </g>
    </svg>""",

    # Ramsar & Maps: Glowing Wetland Water, Lotus & Map Pin
    "maps": """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
      <path d="M10 47 Q21 42 32 47 Q43 52 54 47" fill="none" stroke="#0284c7" stroke-width="3" stroke-linecap="round"/>
      <path d="M14 53 Q23 49 32 53 Q41 57 50 53" fill="none" stroke="#14b8a6" stroke-width="2.4" stroke-linecap="round"/>
      <path d="M32 9 C22 9 16 16.5 16 25 C16 36.5 32 48 32 48 C32 48 48 36.5 48 25 C48 16.5 42 9 32 9 Z" fill="#0d9488" stroke="#0f172a" stroke-width="1.8"/>
      <circle cx="32" cy="24" r="7" fill="#ffffff"/>
      <circle cx="32" cy="24" r="3" fill="#ef4444"/>
      <path d="M41 44 C43 38 49 38 51 44 C47 45 45 45 41 44 Z" fill="#f472b6"/>
    </svg>""",

    # Static Core: Colorful Isometric Stack of NCERT & Atlas Books
    "static": """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
      <rect x="11" y="39" width="42" height="12" rx="3" fill="#2563eb" stroke="#0f172a" stroke-width="1.6"/>
      <rect x="16" y="42" width="32" height="5" rx="1.5" fill="#ffffff"/>
      <rect x="14" y="26" width="39" height="12" rx="3" fill="#dc2626" stroke="#0f172a" stroke-width="1.6"/>
      <rect x="19" y="29" width="29" height="5" rx="1.5" fill="#fef3c7"/>
      <rect x="11" y="13" width="38" height="12" rx="3" fill="#16a34a" stroke="#0f172a" stroke-width="1.6"/>
      <rect x="16" y="16" width="26" height="5" rx="1.5" fill="#dcfce7"/>
      <path d="M40 13 V25 L43.5 22 L47 25 V13 Z" fill="#f59e0b"/>
    </svg>""",

    # Daily Quiz: Shining Golden Trophy & OMR Checklist
    "quiz": """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
      <rect x="10" y="14" width="24" height="32" rx="4" fill="#ffffff" stroke="#16a34a" stroke-width="2"/>
      <path d="M15 24 L18 27 L24 20" fill="none" stroke="#16a34a" stroke-width="2.4" stroke-linecap="round"/>
      <path d="M15 34 L18 37 L24 30" fill="none" stroke="#16a34a" stroke-width="2.4" stroke-linecap="round"/>
      <path d="M33 13 H53 V24 C53 31 48.5 36 43 36 C37.5 36 33 31 33 24 Z" fill="#f59e0b" stroke="#78350f" stroke-width="1.6"/>
      <path d="M33 16 H29 C29 22 31 25 33 25 M53 16 H57 C57 22 55 25 53 25" fill="none" stroke="#d97706" stroke-width="2"/>
      <rect x="41" y="36" width="4" height="9" fill="#b45309"/>
      <rect x="35" y="45" width="16" height="6" rx="2" fill="#92400e"/>
    </svg>""",

    # CA Static Recall: Glowing Brain Bulb + Flip Flashcards + Bookmark
    "recall": """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
      <rect x="10" y="32" width="34" height="22" rx="4" fill="#e9d5ff" stroke="#6b21a8" stroke-width="1.8" transform="rotate(-6 27 43)"/>
      <rect x="15" y="29" width="36" height="24" rx="4" fill="#ffffff" stroke="#7e22ce" stroke-width="2"/>
      <rect x="20" y="35" width="24" height="4" rx="1.5" fill="#7e22ce"/>
      <rect x="20" y="42" width="18" height="3" rx="1.2" fill="#a855f7"/>
      <circle cx="42" cy="20" r="12" fill="#facc15" stroke="#854d0e" stroke-width="1.8"/>
      <path d="M37 20 C37 16.5 47 16.5 47 20 C47 22.5 44.5 23.8 44.5 26 H39.5 C39.5 23.8 37 22.5 37 20 Z" fill="#fef9c3" stroke="#854d0e" stroke-width="1.3"/>
      <path d="M33 9 L35 12 M51 9 L49 12 M42 5 V8" stroke="#ca8a04" stroke-width="2" stroke-linecap="round"/>
    </svg>""",
}


def get_zepto_card_art_uri(key: str) -> str:
    return _svg_data_uri(_ZEPTO_CARD_ART_SVGS.get(key, _ZEPTO_CARD_ART_SVGS["all"]))


# ---------------------------------------------------------------------------
# 2. Tab-Specific Custom Mouse Cursors (28x28 Crisp SVG Data-URIs)
# ---------------------------------------------------------------------------
_CURSOR_SVGS = {
    # Wildlife: Paw print default + Glowing leaf/camera hover
    "wildlife_def": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <ellipse cx="14" cy="18" rx="5.5" ry="4.5" fill="#15803d" stroke="#ffffff" stroke-width="1.5"/>
          <circle cx="8" cy="11" r="2.3" fill="#15803d" stroke="#ffffff" stroke-width="1.2"/>
          <circle cx="12" cy="8" r="2.3" fill="#15803d" stroke="#ffffff" stroke-width="1.2"/>
          <circle cx="17" cy="8" r="2.3" fill="#15803d" stroke="#ffffff" stroke-width="1.2"/>
          <circle cx="21" cy="11" r="2.3" fill="#15803d" stroke="#ffffff" stroke-width="1.2"/>
        </svg>""",
        14, 14
    ),
    "wildlife_ptr": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <path d="M5 23 C6 12 13 6 23 5 C22 15 16 22 5 23 Z" fill="#22c55e" stroke="#ffffff" stroke-width="1.6"/>
          <path d="M5 23 L17 11" stroke="#fef08a" stroke-width="1.6" stroke-linecap="round"/>
        </svg>""",
        6, 22
    ),

    # Polity: Fountain pen nib default + Ashoka Chakra / Gold Stamp hover
    "polity_def": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <path d="M4 4 L15 21 L21 15 Z" fill="#1e3a8a" stroke="#f59e0b" stroke-width="1.5"/>
          <circle cx="12" cy="12" r="2" fill="#fde047"/>
          <line x1="4" y1="4" x2="11" y2="11" stroke="#fde047" stroke-width="1.2"/>
        </svg>""",
        3, 3
    ),
    "polity_ptr": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <circle cx="14" cy="14" r="10.5" fill="#1e3a8a" stroke="#fbbf24" stroke-width="2"/>
          <circle cx="14" cy="14" r="2.2" fill="#fbbf24"/>
          <path d="M14 4 V24 M4 14 H24 M7 7 L21 21 M21 7 L7 21" stroke="#fbbf24" stroke-width="1.1"/>
        </svg>""",
        14, 14
    ),

    # Science & Tech: Rocket/Crosshair default + Radar satellite pointer
    "scitech_def": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <path d="M4 4 L23 11 L15 15 L11 23 Z" fill="#0ea5e9" stroke="#ffffff" stroke-width="1.5"/>
          <circle cx="16" cy="16" r="2" fill="#f97316"/>
        </svg>""",
        4, 4
    ),
    "scitech_ptr": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <circle cx="14" cy="14" r="10" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
          <circle cx="14" cy="14" r="5" fill="none" stroke="#22d3ee" stroke-width="1.4"/>
          <circle cx="14" cy="14" r="2" fill="#f97316"/>
        </svg>""",
        14, 14
    ),

    # World: Globe/Compass needle cursor
    "world_def": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <circle cx="14" cy="14" r="10.5" fill="#0284c7" stroke="#ffffff" stroke-width="1.5"/>
          <ellipse cx="14" cy="14" rx="4.5" ry="10.5" fill="none" stroke="#e0f2fe" stroke-width="1.2"/>
          <line x1="4" y1="14" x2="24" y2="14" stroke="#e0f2fe" stroke-width="1.2"/>
        </svg>""",
        14, 14
    ),
    "world_ptr": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <circle cx="14" cy="14" r="10.5" fill="#0f172a" stroke="#fde047" stroke-width="1.8"/>
          <polygon points="14,5 17,14 14,12 11,14" fill="#ef4444"/>
          <polygon points="14,23 17,14 14,16 11,14" fill="#f8fafc"/>
        </svg>""",
        14, 14
    ),

    # Maps / Ramsar: Location Pin default + Magnifying Glass hover
    "maps_def": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <path d="M14 3 C9.5 3 6 6.5 6 11 C6 17 14 25 14 25 C14 25 22 17 22 11 C22 6.5 18.5 3 14 3 Z" fill="#0d9488" stroke="#ffffff" stroke-width="1.6"/>
          <circle cx="14" cy="11" r="3" fill="#ffffff"/>
        </svg>""",
        14, 24
    ),
    "maps_ptr": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <circle cx="12" cy="12" r="7.5" fill="#e0f2fe" stroke="#0f172a" stroke-width="2"/>
          <line x1="17.5" y1="17.5" x2="24.5" y2="24.5" stroke="#0d9488" stroke-width="3.2" stroke-linecap="round"/>
        </svg>""",
        12, 12
    ),

    # Default Feed: Clean pen/highlighter note cursor
    "default_def": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <path d="M4 4 L12 22 L15 15 L22 12 Z" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/>
        </svg>""",
        4, 4
    ),
    "default_ptr": (
        """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 28 28">
          <path d="M5 23 L8 15 L19 4 L24 9 L13 20 Z" fill="#f59e0b" stroke="#0f172a" stroke-width="1.5"/>
        </svg>""",
        5, 23
    ),
}


def resolve_tab_theme_key(active_tab: str) -> str:
    t = (active_tab or "").lower()
    if "wildlife" in t:
        return "wildlife"
    if "polity" in t or "static" in t or "karnataka" in t:
        return "polity"
    if "sci" in t or "ops" in t or "overhead" in t:
        return "scitech"
    if "world" in t or "international" in t:
        return "world"
    if "map" in t or "ramsar" in t:
        return "maps"
    return "default"


def get_tab_cursor_css(active_tab: str) -> str:
    theme = resolve_tab_theme_key(active_tab)
    def_svg, dx, dy = _CURSOR_SVGS[f"{theme}_def"]
    ptr_svg, px, py = _CURSOR_SVGS[f"{theme}_ptr"]
    def_uri = _svg_data_uri(def_svg)
    ptr_uri = _svg_data_uri(ptr_svg)
    return f"""
    <style id="yt-dynamic-cursor-css">
        html, body, .stApp, [data-testid="stAppViewContainer"] {{
            cursor: url("{def_uri}") {dx} {dy}, auto !important;
        }}
        a, button, [role="button"], summary, label, input[type="radio"], input[type="checkbox"], select {{
            cursor: url("{ptr_uri}") {px} {py}, pointer !important;
        }}
    </style>
    """


def get_click_feedback_bridge_html(active_tab: str) -> str:
    """
    Injects lightweight, non-blocking click burst animations (`pointer-events: none`) into both
    parent Streamlit window and current frame, synchronized to the active tab theme.
    """
    theme = resolve_tab_theme_key(active_tab)
    return f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8" /></head>
<body style="margin:0;padding:0;background:transparent;">
<script>
(function() {{
    var theme = "{theme}";
    var docs = [document];
    try {{
        if (window.parent && window.parent.document && window.parent.document !== document) {{
            docs.push(window.parent.document);
        }}
    }} catch (e) {{}}

    var styleCss = `
        @keyframes ytFxRipple {{
            0% {{ transform: translate(-50%, -50%) scale(0.25); opacity: 0.95; }}
            100% {{ transform: translate(-50%, -50%) scale(2.6); opacity: 0; }}
        }}
        @keyframes ytFxRadar {{
            0% {{ transform: translate(-50%, -50%) scale(0.2) rotate(0deg); opacity: 0.95; }}
            100% {{ transform: translate(-50%, -50%) scale(2.8) rotate(90deg); opacity: 0; }}
        }}
        .yt-click-burst {{
            position: fixed;
            pointer-events: none;
            z-index: 2147483647;
            width: 30px;
            height: 30px;
            border-radius: 50%;
            box-sizing: border-box;
        }}
        .yt-burst-wildlife {{
            border: 2.5px solid #10b981;
            box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.22);
            animation: ytFxRipple 0.62s ease-out forwards;
        }}
        .yt-burst-polity {{
            border: 2.5px solid #f59e0b;
            background: radial-gradient(circle, rgba(245,158,11,0.32) 0%, transparent 70%);
            animation: ytFxRipple 0.55s ease-out forwards;
        }}
        .yt-burst-scitech {{
            border: 2px dashed #0ea5e9;
            box-shadow: 0 0 12px rgba(14, 165, 233, 0.45);
            animation: ytFxRadar 0.6s ease-out forwards;
        }}
        .yt-burst-world {{
            border: 2.5px solid #2563eb;
            box-shadow: 0 0 10px rgba(37, 99, 235, 0.35);
            animation: ytFxRipple 0.6s ease-out forwards;
        }}
        .yt-burst-maps {{
            border: 2.5px solid #ef4444;
            box-shadow: 0 0 0 5px rgba(13, 148, 136, 0.25);
            animation: ytFxRipple 0.65s ease-out forwards;
        }}
        .yt-burst-default {{
            border: 2px solid #f59e0b;
            background: rgba(245, 158, 11, 0.14);
            animation: ytFxRipple 0.5s ease-out forwards;
        }}
    `;

    docs.forEach(function(doc) {{
        try {{
            doc.__ytActiveTheme = theme;
            var oldStyle = doc.getElementById("yt-click-fx-style");
            if (!oldStyle) {{
                var st = doc.createElement("style");
                st.id = "yt-click-fx-style";
                st.textContent = styleCss;
                (doc.head || doc.documentElement).appendChild(st);
            }}
            if (!doc.__ytClickFxBound) {{
                doc.__ytClickFxBound = true;
                doc.addEventListener("pointerdown", function(ev) {{
                    var curTheme = doc.__ytActiveTheme || "default";
                    var fx = doc.createElement("div");
                    fx.className = "yt-click-burst yt-burst-" + curTheme;
                    fx.style.left = ev.clientX + "px";
                    fx.style.top = ev.clientY + "px";
                    (doc.body || doc.documentElement).appendChild(fx);
                    setTimeout(function() {{
                        if (fx && fx.parentNode) fx.parentNode.removeChild(fx);
                    }}, 660);
                }}, true);
            }}
        }} catch (err) {{}}
    }});
}})();
</script>
</body>
</html>"""


def resolve_launch_video_urls() -> tuple:
    """
    Resolves `(desktop_rel_or_url, mobile_rel_or_url)` cleanly across ALL deployment layouts:
    1) Streamlit static serving (`app/static/videos/...`) when enabled & folder exists
    2) Streamlit internal `media_file_mgr` (`/media/<hash>.mp4`) scanning `static/videos/`,
       `videos/`, and repo root `.` — works cleanly even without `.streamlit/config.toml`!
    3) Public GitHub Raw CDN fallback if no local MP4 copy exists.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    static_enabled = False
    try:
        from streamlit import config as st_config
        static_enabled = bool(st_config.get_option("server.enableStaticServing"))
    except Exception:
        static_enabled = False

    def _resolve_one(fname: str, coord: str) -> str:
        static_file = os.path.join(base_dir, "static", "videos", fname)
        if static_enabled and os.path.exists(static_file):
            return f"app/static/videos/{fname}"

        for candidate in (
            static_file,
            os.path.join(base_dir, "videos", fname),
            os.path.join(base_dir, fname),
        ):
            if os.path.exists(candidate):
                try:
                    from streamlit import runtime
                    if runtime.exists():
                        url = runtime.get_instance().media_file_mgr.add(
                            candidate, "video/mp4", coordinates=coord
                        )
                        if url:
                            return url
                except Exception:
                    pass
                break

        return f"https://raw.githubusercontent.com/prakashupscnotes-rgb/pib-upsc-agent/main/static/videos/{fname}"

    return (
        _resolve_one("You_To_UPSC_no_emblem.mp4", "yt_intro_desktop"),
        _resolve_one("You_To_UPSC_vertical.mp4", "yt_intro_mobile"),
    )


def get_launch_intro_overlay_html(replay_nonce: str = "") -> str:
    """
    Injects a responsive full-viewport launch intro video overlay into the parent Streamlit
    window (`window.parent.document`). Automatically plays `You_To_UPSC_no_emblem.mp4`
    full-screen on desktop/landscape viewports and switches dynamically to
    `You_To_UPSC_vertical.mp4` in a 9:16 mobile vertical frame on phones/portrait viewports.
    """
    safe_nonce = (replay_nonce or "").replace('"', "").replace("'", "")
    desktop_rel, mobile_rel = resolve_launch_video_urls()
    desktop_rel_json = json.dumps(desktop_rel)
    mobile_rel_json = json.dumps(mobile_rel)
    return f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8" /></head>
<body style="margin:0;padding:0;background:transparent;">
<script>
(function() {{
    var replayNonce = "{safe_nonce}";
    var pw = window;
    var pd = document;
    try {{
        if (window.parent && window.parent.document) {{
            pw = window.parent;
            pd = window.parent.document;
        }}
    }} catch (e) {{}}

    var token = replayNonce || "initial";
    var stateKey = "__ytUpscIntroShownNonce";
    if (pw[stateKey] === token || (pd.documentElement && pd.documentElement.dataset.ytIntroDone === token)) return;
    pw[stateKey] = token;

    var prev = pd.getElementById("yt-launch-intro-overlay");
    if (prev && prev.parentNode) prev.parentNode.removeChild(prev);

    var basePath = (pw.location.pathname || "/").replace(/\\/+$/, "");
    function buildCandidates(relOrUrl, ghFname) {{
        var rawCdn = "https://raw.githubusercontent.com/prakashupscnotes-rgb/pib-upsc-agent/main/static/videos/" + ghFname;
        if (/^https?:\\/\\//i.test(relOrUrl)) return [relOrUrl];
        var cleanRel = String(relOrUrl || "").replace(/^\\/+/, "");
        var list = [];
        if (basePath) list.push(pw.location.origin + basePath + "/" + cleanRel);
        list.push(pw.location.origin + "/" + cleanRel);
        list.push(rawCdn);
        return list;
    }}
    var desktopCandidates = buildCandidates({desktop_rel_json}, "You_To_UPSC_no_emblem.mp4");
    var mobileCandidates = buildCandidates({mobile_rel_json}, "You_To_UPSC_vertical.mp4");

    var styleId = "yt-launch-intro-style";
    if (!pd.getElementById(styleId)) {{
        var stEl = pd.createElement("style");
        stEl.id = styleId;
        stEl.textContent = `
            #yt-launch-intro-overlay {{
                position: fixed;
                inset: 0;
                width: 100vw;
                height: 100dvh;
                z-index: 2147483647;
                background: radial-gradient(circle at center, #0f172a 0%, #020617 75%);
                display: flex;
                align-items: center;
                justify-content: center;
                overflow: hidden;
                opacity: 1;
                transition: opacity 0.45s ease;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            }}
            #yt-launch-intro-overlay.yt-intro-hiding {{
                opacity: 0;
                pointer-events: none;
            }}
            .yt-intro-stage {{
                position: relative;
                width: 100%;
                height: 100%;
                display: flex;
                align-items: center;
                justify-content: center;
            }}
            .yt-intro-stage.is-desktop {{
                width: 100vw;
                height: 100dvh;
            }}
            .yt-intro-stage.is-mobile {{
                width: min(100vw, calc(100dvh * 9 / 16));
                height: min(100dvh, calc(100vw * 16 / 9));
                max-width: 100vw;
                max-height: 100dvh;
                aspect-ratio: 9 / 16;
                border-radius: 14px;
                overflow: hidden;
                box-shadow: 0 24px 64px rgba(0, 0, 0, 0.75);
            }}
            #yt-launch-intro-video {{
                width: 100%;
                height: 100%;
                display: block;
                background: #000000;
            }}
            .yt-intro-stage.is-desktop #yt-launch-intro-video {{
                object-fit: contain;
            }}
            .yt-intro-stage.is-mobile #yt-launch-intro-video {{
                object-fit: cover;
            }}
            .yt-intro-topbar {{
                position: fixed;
                top: max(14px, env(safe-area-inset-top));
                left: 16px;
                right: 16px;
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 10px;
                z-index: 5;
                pointer-events: none;
            }}
            .yt-intro-brand-pill {{
                pointer-events: auto;
                display: inline-flex;
                align-items: center;
                gap: 8px;
                padding: 7px 14px;
                border-radius: 999px;
                background: rgba(15, 23, 42, 0.76);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255, 255, 255, 0.22);
                color: #f8fafc;
                font-size: 12.5px;
                font-weight: 800;
                letter-spacing: 0.3px;
                white-space: nowrap;
            }}
            .yt-intro-mode-chip {{
                background: rgba(245, 158, 11, 0.2);
                color: #fde68a;
                border: 1px solid rgba(251, 191, 36, 0.45);
                padding: 2px 8px;
                border-radius: 999px;
                font-size: 10.5px;
                font-weight: 800;
                white-space: nowrap;
            }}
            .yt-intro-actions {{
                pointer-events: auto;
                display: flex;
                align-items: center;
                gap: 8px;
                flex-wrap: nowrap;
                justify-content: flex-end;
            }}
            .yt-intro-btn {{
                appearance: none;
                border: 1px solid rgba(255, 255, 255, 0.28);
                background: rgba(15, 23, 42, 0.8);
                backdrop-filter: blur(10px);
                color: #ffffff;
                border-radius: 999px;
                padding: 7px 14px;
                font-size: 12px;
                font-weight: 800;
                white-space: nowrap;
                cursor: pointer;
                transition: transform 0.14s ease, background 0.14s ease;
            }}
            .yt-intro-btn:hover {{
                transform: translateY(-1px);
                background: rgba(30, 41, 59, 0.96);
            }}
            .yt-intro-btn.skip {{
                background: linear-gradient(135deg, #f59e0b 0%, #ef4444 100%);
                color: #ffffff;
                border-color: rgba(255, 255, 255, 0.45);
                box-shadow: 0 6px 20px rgba(239, 68, 68, 0.45);
            }}
            .yt-intro-progress-wrap {{
                position: fixed;
                bottom: max(18px, env(safe-area-inset-bottom));
                left: 50%;
                transform: translateX(-50%);
                width: min(520px, 88vw);
                z-index: 5;
                display: flex;
                flex-direction: column;
                gap: 6px;
                pointer-events: none;
            }}
            .yt-intro-meta-row {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                color: rgba(248, 250, 252, 0.9);
                font-size: 11px;
                font-weight: 700;
                text-shadow: 0 1px 4px rgba(0,0,0,0.85);
            }}
            .yt-intro-bar-track {{
                width: 100%;
                height: 4px;
                border-radius: 999px;
                background: rgba(255, 255, 255, 0.22);
                overflow: hidden;
            }}
            .yt-intro-bar-fill {{
                width: 0%;
                height: 100%;
                border-radius: 999px;
                background: linear-gradient(90deg, #38bdf8 0%, #f59e0b 55%, #ef4444 100%);
                transition: width 0.15s linear;
            }}
            @media (max-width: 640px) {{
                .yt-intro-topbar {{ top: max(10px, env(safe-area-inset-top)); left: 10px; right: 10px; gap: 6px; }}
                .yt-intro-brand-pill {{ font-size: 10.5px; padding: 5px 9px; }}
                .yt-intro-mode-chip {{ display: none; }}
                #yt-intro-fs-btn {{ display: none; }}
                .yt-intro-actions {{ gap: 5px; }}
                .yt-intro-btn {{ font-size: 10.5px; padding: 5px 10px; }}
            }}
        `;
        (pd.head || pd.documentElement).appendChild(stEl);
    }}

    var overlay = pd.createElement("div");
    overlay.id = "yt-launch-intro-overlay";
    overlay.innerHTML = `
        <div class="yt-intro-topbar">
            <div class="yt-intro-brand-pill">
                <span>🦅 YOU TO UPSC</span>
                <span class="yt-intro-mode-chip" id="yt-intro-mode-chip">🖥️ Desktop</span>
            </div>
            <div class="yt-intro-actions">
                <button type="button" class="yt-intro-btn" id="yt-intro-sound-btn">🔊 Sound</button>
                <button type="button" class="yt-intro-btn" id="yt-intro-fs-btn">⛶ Fullscreen</button>
                <button type="button" class="yt-intro-btn skip" id="yt-intro-skip-btn">Skip Intro →</button>
            </div>
        </div>
        <div class="yt-intro-stage" id="yt-intro-stage">
            <video id="yt-launch-intro-video" autoplay playsinline preload="metadata" disablePictureInPicture></video>
        </div>
        <div class="yt-intro-progress-wrap">
            <div class="yt-intro-meta-row">
                <span>Loading Current Affairs Portal...</span>
                <span id="yt-intro-timer">10s</span>
            </div>
            <div class="yt-intro-bar-track">
                <div class="yt-intro-bar-fill" id="yt-intro-bar-fill"></div>
            </div>
        </div>
    `;

    var prevOverflow = pd.documentElement.style.overflow || "";
    pd.documentElement.style.overflow = "hidden";
    (pd.body || pd.documentElement).appendChild(overlay);

    var stage = overlay.querySelector("#yt-intro-stage");
    var vid = overlay.querySelector("#yt-launch-intro-video");
    var modeChip = overlay.querySelector("#yt-intro-mode-chip");
    var soundBtn = overlay.querySelector("#yt-intro-sound-btn");
    var fsBtn = overlay.querySelector("#yt-intro-fs-btn");
    var skipBtn = overlay.querySelector("#yt-intro-skip-btn");
    var fillEl = overlay.querySelector("#yt-intro-bar-fill");
    var timerEl = overlay.querySelector("#yt-intro-timer");

    var currentMode = null;
    var candidateIdx = 0;
    var activeQueue = [];
    var closed = false;
    var safetyTimer = null;
    var stalledTimer = null;

    function isMobileViewport() {{
        return (pw.innerWidth <= 767) || (pw.innerHeight > pw.innerWidth);
    }}

    function unlockAudioOnGesture(ev) {{
        if (closed) return;
        if (ev && ev.target && (
            (skipBtn && (ev.target === skipBtn || skipBtn.contains(ev.target))) ||
            (soundBtn && (ev.target === soundBtn || soundBtn.contains(ev.target)))
        )) return;
        vid.muted = false;
        vid.volume = 1.0;
        soundBtn.textContent = "🔊 Sound";
        var p = vid.play();
        if (p && p.catch) p.catch(function() {{}});
        overlay.removeEventListener("pointerdown", unlockAudioOnGesture);
        pd.removeEventListener("keydown", unlockAudioOnGesture);
    }}

    function closeIntro() {{
        if (closed) return;
        closed = true;
        if (safetyTimer) clearTimeout(safetyTimer);
        if (stalledTimer) clearTimeout(stalledTimer);
        pw.removeEventListener("resize", handleResize);
        pw.removeEventListener("orientationchange", handleResize);
        overlay.removeEventListener("pointerdown", unlockAudioOnGesture);
        pd.removeEventListener("keydown", unlockAudioOnGesture);
        try {{
            if (pd.documentElement) pd.documentElement.dataset.ytIntroDone = token;
            if (pd.fullscreenElement && pd.exitFullscreen) {{
                pd.exitFullscreen().catch(function() {{}});
            }}
        }} catch (e) {{}}
        try {{
            vid.pause();
            vid.removeAttribute("src");
            vid.load();
        }} catch (e) {{}}
        overlay.classList.add("yt-intro-hiding");
        pd.documentElement.style.overflow = prevOverflow;
        setTimeout(function() {{
            if (overlay && overlay.parentNode) overlay.parentNode.removeChild(overlay);
        }}, 460);
    }}

    function loadCandidate(idx, resumeAt) {{
        if (closed || idx >= activeQueue.length) {{
            closeIntro();
            return;
        }}
        candidateIdx = idx;
        vid.src = activeQueue[idx];
        if (resumeAt > 0) {{
            vid.addEventListener("loadedmetadata", function onMeta() {{
                vid.removeEventListener("loadedmetadata", onMeta);
                try {{ vid.currentTime = Math.min(resumeAt, Math.max(0, (vid.duration || 10) - 0.3)); }} catch (e) {{}}
            }});
        }}
        vid.muted = false;
        vid.volume = 1.0;
        soundBtn.textContent = "🔊 Sound";
        var playPromise = vid.play();
        if (playPromise && playPromise.catch) {{
            playPromise.catch(function() {{
                if (closed) return;
                // Browser blocked unmuted autoplay on cold load: keep playing cleanly and unmute on first tap
                vid.muted = true;
                soundBtn.textContent = "🔇 Tap Sound";
                overlay.addEventListener("pointerdown", unlockAudioOnGesture);
                pd.addEventListener("keydown", unlockAudioOnGesture);
                var mp = vid.play();
                if (mp && mp.catch) mp.catch(function() {{}});
            }});
        }}
    }}

    function applyResponsiveSource(preserveTime) {{
        if (closed) return;
        var mobile = isMobileViewport();
        var nextMode = mobile ? "mobile" : "desktop";
        if (nextMode === currentMode) return;
        var resumeAt = (preserveTime && vid.currentTime && !isNaN(vid.currentTime)) ? vid.currentTime : 0;
        currentMode = nextMode;
        activeQueue = mobile ? mobileCandidates : desktopCandidates;
        stage.classList.toggle("is-mobile", mobile);
        stage.classList.toggle("is-desktop", !mobile);
        modeChip.textContent = mobile ? "📱 Mobile 9:16" : "🖥️ Desktop Fullscreen";
        loadCandidate(0, resumeAt);
    }}

    function handleResize() {{
        applyResponsiveSource(true);
    }}

    pw.addEventListener("resize", handleResize);
    pw.addEventListener("orientationchange", handleResize);

    soundBtn.addEventListener("click", function(ev) {{
        ev.stopPropagation();
        overlay.removeEventListener("pointerdown", unlockAudioOnGesture);
        pd.removeEventListener("keydown", unlockAudioOnGesture);
        vid.muted = !vid.muted;
        if (!vid.muted) {{
            vid.volume = 1.0;
            var p = vid.play();
            if (p && p.catch) p.catch(function() {{}});
        }}
        soundBtn.textContent = vid.muted ? "🔇 Sound" : "🔊 Sound";
    }});

    fsBtn.addEventListener("click", function(ev) {{
        ev.stopPropagation();
        try {{
            if (!pd.fullscreenElement && overlay.requestFullscreen) {{
                overlay.requestFullscreen().catch(function() {{}});
            }} else if (pd.fullscreenElement && pd.exitFullscreen) {{
                pd.exitFullscreen().catch(function() {{}});
            }}
        }} catch (e) {{}}
    }});

    skipBtn.addEventListener("click", function(ev) {{
        ev.stopPropagation();
        closeIntro();
    }});

    vid.addEventListener("timeupdate", function() {{
        if (!vid.duration || isNaN(vid.duration)) return;
        var pct = Math.min(100, (vid.currentTime / vid.duration) * 100);
        fillEl.style.width = pct.toFixed(1) + "%";
        var rem = Math.max(0, Math.ceil(vid.duration - vid.currentTime));
        timerEl.textContent = rem + "s";
    }});

    vid.addEventListener("ended", closeIntro);
    vid.addEventListener("error", function() {{
        if (closed) return;
        if (candidateIdx + 1 < activeQueue.length) {{
            loadCandidate(candidateIdx + 1, 0);
        }} else {{
            closeIntro();
        }}
    }});

    // Auto-dismiss quickly if slow mobile networks stall initial buffering, and keep a 15s hard safety cap
    stalledTimer = setTimeout(function() {{
        if (!closed && vid.readyState < 2) {{
            closeIntro();
        }}
    }}, 4500);
    safetyTimer = setTimeout(closeIntro, 15000);
    applyResponsiveSource(false);
}})();
</script>
</body>
</html>"""


def _resolve_static_or_media_url(rel_static_path: str, mime: str, coord: str) -> str:
    """Resolves a file under static/ to app/static/... when static serving is enabled, or Streamlit media URL."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(base_dir, "static", rel_static_path.replace("/", os.sep))
    static_enabled = False
    try:
        from streamlit import config as st_config
        static_enabled = bool(st_config.get_option("server.enableStaticServing"))
    except Exception:
        static_enabled = False
    if static_enabled and os.path.exists(full_path):
        return f"app/static/{rel_static_path.lstrip('/')}"
    if os.path.exists(full_path):
        try:
            from streamlit import runtime
            if runtime.exists():
                u = runtime.get_instance().media_file_mgr.add(full_path, mime, coordinates=coord)
                if u:
                    return u
        except Exception:
            pass
    return f"app/static/{rel_static_path.lstrip('/')}"


def get_pwa_head_bridge_html() -> str:
    """
    Injects Apple Touch Icons, Android/Chrome Web App Manifest, and favicons into
    window.parent.document.head so 'Add to Home Screen' uses the crisp You To UPSC logo.
    """
    apple_180 = _resolve_static_or_media_url("icons/apple-touch-icon.png", "image/png", "yt_pwa_apple_180")
    apple_152 = _resolve_static_or_media_url("icons/apple-touch-icon-152.png", "image/png", "yt_pwa_apple_152")
    icon_192 = _resolve_static_or_media_url("icons/icon-192.png", "image/png", "yt_pwa_icon_192")
    icon_512 = _resolve_static_or_media_url("icons/icon-512.png", "image/png", "yt_pwa_icon_512")
    icon_mask = _resolve_static_or_media_url("icons/icon-maskable-512.png", "image/png", "yt_pwa_icon_mask")
    fav_32 = _resolve_static_or_media_url("icons/favicon-32.png", "image/png", "yt_pwa_fav_32")
    manifest_rel = _resolve_static_or_media_url("manifest.webmanifest", "application/manifest+json", "yt_pwa_manifest")

    cfg_json = json.dumps({
        "apple180": apple_180,
        "apple152": apple_152,
        "icon192": icon_192,
        "icon512": icon_512,
        "iconMask": icon_mask,
        "fav32": fav_32,
        "manifest": manifest_rel,
    })

    return f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8" /></head>
<body style="margin:0;padding:0;background:transparent;">
<script>
(function() {{
    var cfg = {cfg_json};
    var pw = window;
    var pd = document;
    try {{
        if (window.parent && window.parent.document) {{
            pw = window.parent;
            pd = window.parent.document;
        }}
    }} catch (e) {{}}
    var head = pd.head || pd.documentElement;
    if (!head || pd.getElementById("yt-pwa-manifest-link")) return;

    var basePath = (pw.location.pathname || "/").replace(/\\/+$/, "");
    function absUrl(rel) {{
        if (/^https?:\\/\\//i.test(rel)) return rel;
        var clean = String(rel || "").replace(/^\\/+/, "");
        return pw.location.origin + (basePath ? basePath + "/" : "/") + clean;
    }}

    // Replace Streamlit default shortcut icons so mobile bookmarks & iOS/Android pick our emblem
    var stale = head.querySelectorAll("link[rel='icon'], link[rel='shortcut icon'], link[rel='apple-touch-icon'], link[rel='apple-touch-icon-precomposed'], link[rel='manifest']");
    stale.forEach(function(el) {{
        if (el && el.parentNode) el.parentNode.removeChild(el);
    }});

    function addLink(id, rel, href, extra) {{
        var lk = pd.createElement("link");
        if (id) lk.id = id;
        lk.rel = rel;
        lk.href = href;
        if (extra) {{
            Object.keys(extra).forEach(function(k) {{ lk.setAttribute(k, extra[k]); }});
        }}
        head.appendChild(lk);
    }}

    function addMeta(name, content) {{
        var existing = head.querySelector("meta[name='" + name + "']");
        if (existing) {{
            existing.setAttribute("content", content);
            return;
        }}
        var m = pd.createElement("meta");
        m.setAttribute("name", name);
        m.setAttribute("content", content);
        head.appendChild(m);
    }}

    addLink("yt-pwa-fav32", "icon", absUrl(cfg.fav32), {{ type: "image/png", sizes: "32x32" }});
    addLink("yt-pwa-icon192", "icon", absUrl(cfg.icon192), {{ type: "image/png", sizes: "192x192" }});
    addLink("yt-pwa-shortcut", "shortcut icon", absUrl(cfg.icon192), {{ type: "image/png" }});
    addLink("yt-pwa-apple180", "apple-touch-icon", absUrl(cfg.apple180), {{ sizes: "180x180" }});
    addLink("yt-pwa-apple152", "apple-touch-icon", absUrl(cfg.apple152), {{ sizes: "152x152" }});
    addLink("yt-pwa-apple-pre", "apple-touch-icon-precomposed", absUrl(cfg.apple180), {{ sizes: "180x180" }});
    addLink("yt-pwa-manifest-link", "manifest", absUrl(cfg.manifest));

    addMeta("apple-mobile-web-app-capable", "yes");
    addMeta("mobile-web-app-capable", "yes");
    addMeta("apple-mobile-web-app-title", "You to Upsc");
    addMeta("application-name", "You to Upsc");
    addMeta("apple-mobile-web-app-status-bar-style", "black-translucent");
    addMeta("theme-color", "#0f172a");
}})();
</script>
</body>
</html>"""


def get_sticky_nav_and_scroll_bridge_html(active_tab: str, scroll_nonce: int = 0, dark_mode: bool = False) -> str:
    """
    Pins the top navigation tab bar cleanly during vertical scroll on desktop & mobile,
    scrolls back to the top whenever a section/header tab is clicked, centers the active
    tab horizontally on narrow screens, drives browser Web Speech API audio summary buttons,
    flushes 2-way Map/Wildlife Vault bookmarks into SQLite when opening GS Vault,
    and renders a lightweight floating Back-to-Top button.
    """
    safe_tab_json = json.dumps(str(active_tab or ""))
    nav_bg = "rgba(15, 23, 42, 0.94)" if dark_mode else "rgba(248, 250, 252, 0.96)"
    nav_border = "rgba(51, 65, 85, 0.75)" if dark_mode else "rgba(203, 213, 225, 0.7)"
    return f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8" /></head>
<body style="margin:0;padding:0;background:transparent;">
<script>
(function() {{
    var activeTab = {safe_tab_json};
    var scrollNonce = {int(scroll_nonce)};
    var pw = window;
    var pd = document;
    try {{
        if (window.parent && window.parent.document) {{
            pw = window.parent;
            pd = window.parent.document;
        }}
    }} catch (e) {{}}

    var styleId = "yt-sticky-nav-style";
    var stickyCss = `
        html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"], .block-container {{
            overflow-x: clip !important;
        }}
        .yt-sticky-hdr, .yt-sticky-nav {{
            position: sticky !important;
            background: {nav_bg} !important;
            backdrop-filter: blur(10px) !important;
            -webkit-backdrop-filter: blur(10px) !important;
            transition: box-shadow 0.18s ease !important;
        }}
        .yt-sticky-hdr {{
            top: 2.05rem !important;
            z-index: 995 !important;
            padding-top: 2px !important;
        }}
        .yt-sticky-nav {{
            top: var(--yt-nav-top, 2.05rem) !important;
            z-index: 990 !important;
            padding-top: 2px !important;
            padding-bottom: 4px !important;
            border-bottom: 1px solid {nav_border} !important;
        }}
        .yt-sticky-nav.is-scrolled {{
            box-shadow: 0 8px 22px -12px rgba(15, 23, 42, 0.28) !important;
        }}
        @media (max-width: 1080px) {{
            .yt-sticky-hdr, .yt-sticky-nav {{
                position: static !important;
                background: transparent !important;
                backdrop-filter: none !important;
                -webkit-backdrop-filter: none !important;
                border-bottom: none !important;
            }}
        }}
        #yt-scroll-top-fab {{
            position: fixed;
            right: 16px;
            bottom: max(18px, env(safe-area-inset-bottom));
            z-index: 998;
            display: inline-flex;
            align-items: center;
            gap: 5px;
            padding: 9px 14px;
            border-radius: 999px;
            border: 1.5px solid #fbbf24;
            background: #0f172a;
            color: #ffffff;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            font-size: 12px;
            font-weight: 800;
            cursor: pointer;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.28);
            opacity: 0;
            transform: translateY(12px);
            pointer-events: none;
            transition: opacity 0.2s ease, transform 0.2s ease;
        }}
        #yt-scroll-top-fab.visible {{
            opacity: 1;
            transform: translateY(0);
            pointer-events: auto;
        }}
    `;

    var stEl = pd.getElementById(styleId);
    if (!stEl) {{
        stEl = pd.createElement("style");
        stEl.id = styleId;
        (pd.head || pd.documentElement).appendChild(stEl);
    }}
    stEl.textContent = stickyCss;

    function getStickyTargetFromAnchor(clsName) {{
        var anchor = pd.querySelector("." + clsName);
        if (!anchor) return null;
        var wrap = anchor.closest("div[data-testid='stLayoutWrapper']") || anchor.closest("div.stElementContainer");
        if (!wrap) return null;
        var next = wrap.nextElementSibling;
        if (!next) return null;
        // Walk up if nested inside an intermediate stLayoutWrapper so sticky applies to direct child of stVerticalBlock
        if (next.parentElement && next.parentElement.getAttribute("data-testid") !== "stVerticalBlock") {{
            var outer = next.parentElement.closest("div[data-testid='stVerticalBlock'] > div");
            if (outer) return outer;
        }}
        return next;
    }}

    function scrollAllToTop(smooth) {{
        var targets = [
            pd.querySelector("[data-testid='stMain']"),
            pd.querySelector("[data-testid='stAppViewContainer']"),
            pd.querySelector("section.main"),
            pd.scrollingElement,
            pd.documentElement,
            pd.body
        ];
        targets.forEach(function(el) {{
            if (!el) return;
            try {{
                if (typeof el.scrollTo === "function") {{
                    el.scrollTo({{ top: 0, behavior: smooth ? "smooth" : "auto" }});
                }} else {{
                    el.scrollTop = 0;
                }}
            }} catch (e) {{
                try {{ el.scrollTop = 0; }} catch (e2) {{}}
            }}
        }});
        try {{
            pw.scrollTo({{ top: 0, behavior: smooth ? "smooth" : "auto" }});
        }} catch (e) {{}}
    }}

    function currentScrollY() {{
        var y = pw.scrollY || pw.pageYOffset || 0;
        var candidates = [
            pd.querySelector("[data-testid='stMain']"),
            pd.querySelector("[data-testid='stAppViewContainer']"),
            pd.scrollingElement
        ];
        candidates.forEach(function(el) {{
            if (el && el.scrollTop > y) y = el.scrollTop;
        }});
        return y;
    }}

    function syncStickyClassesAndOffsets() {{
        var hdrEl = getStickyTargetFromAnchor("hdr-bar-anchor");
        var navEl = getStickyTargetFromAnchor("nav-tabs-anchor");
        if (hdrEl) hdrEl.classList.add("yt-sticky-hdr");
        if (navEl) navEl.classList.add("yt-sticky-nav");

        function updateNavOffset() {{
            if (!navEl) return;
            if (pw.innerWidth <= 768 || !hdrEl) {{
                navEl.style.setProperty("--yt-nav-top", "2.05rem");
            }} else {{
                var h = Math.ceil(hdrEl.getBoundingClientRect().height || 50);
                navEl.style.setProperty("--yt-nav-top", "calc(2.05rem + " + (h + 4) + "px)");
            }}
        }}
        updateNavOffset();

        if (hdrEl && !hdrEl.__ytObs && typeof pw.ResizeObserver === "function") {{
            hdrEl.__ytObs = new pw.ResizeObserver(updateNavOffset);
            hdrEl.__ytObs.observe(hdrEl);
        }}

        // Center active tab button horizontally on mobile/tablet scroll strip
        if (navEl) {{
            var activeBtn = navEl.querySelector("button[kind='primary'], button[data-testid='stBaseButton-primary']");
            if (activeBtn && typeof activeBtn.scrollIntoView === "function") {{
                try {{
                    activeBtn.scrollIntoView({{ behavior: "smooth", inline: "center", block: "nearest" }});
                }} catch (e) {{}}
            }}
        }}

        var fab = pd.getElementById("yt-scroll-top-fab");
        if (!fab) {{
            fab = pd.createElement("button");
            fab.id = "yt-scroll-top-fab";
            fab.type = "button";
            fab.title = "Back to Top";
            fab.textContent = "↑ Top";
            fab.addEventListener("click", function() {{ scrollAllToTop(true); }});
            (pd.body || pd.documentElement).appendChild(fab);
        }}

        function onScrollCheck() {{
            var y = currentScrollY();
            if (navEl) navEl.classList.toggle("is-scrolled", y > 24);
            fab.classList.toggle("visible", y > 320);
        }}

        if (!pw.__ytScrollBound) {{
            pw.__ytScrollBound = true;
            pw.addEventListener("scroll", onScrollCheck, {{ passive: true }});
            pd.addEventListener("scroll", onScrollCheck, {{ passive: true, capture: true }});
            pw.addEventListener("resize", updateNavOffset, {{ passive: true }});
        }}
        onScrollCheck();
    }}

    syncStickyClassesAndOffsets();

    // Scroll back to top whenever a tab / header nav button was clicked (detected via nonce or active tab change)
    var prevNonce = pw.__ytLastScrollNonce;
    var prevTab = pw.__ytLastActiveTab;
    pw.__ytLastScrollNonce = scrollNonce;
    pw.__ytLastActiveTab = activeTab;

    if ((prevNonce !== undefined && prevNonce !== scrollNonce) || (prevTab !== undefined && prevTab !== activeTab)) {{
        scrollAllToTop(false);
        setTimeout(function() {{
            syncStickyClassesAndOffsets();
            scrollAllToTop(true);
        }}, 60);
    }}

    // 1. Web Speech API Audio Summary handler (.yt-tts-btn)
    if (!pw.__ytTtsBound) {{
        pw.__ytTtsBound = true;
        pd.addEventListener("click", function(ev) {{
            var btn = ev.target && ev.target.closest ? ev.target.closest(".yt-tts-btn") : null;
            if (!btn) return;
            ev.preventDefault();
            if (!("speechSynthesis" in pw)) {{
                btn.textContent = "🔇 Audio N/A";
                return;
            }}
            var wasSpeaking = btn.classList.contains("speaking");
            try {{ pw.speechSynthesis.cancel(); }} catch (e) {{}}
            pd.querySelectorAll(".yt-tts-btn.speaking").forEach(function(other) {{
                other.classList.remove("speaking");
                other.textContent = "🔊 Listen";
            }});
            if (wasSpeaking) return;
            var txt = btn.getAttribute("data-tts") || "";
            if (!txt.trim()) return;
            var utter = new pw.SpeechSynthesisUtterance(txt);
            utter.lang = "en-IN";
            utter.rate = 1.02;
            btn.classList.add("speaking");
            btn.textContent = "⏹ Stop";
            utter.onend = function() {{
                btn.classList.remove("speaking");
                btn.textContent = "🔊 Listen";
            }};
            utter.onerror = function() {{
                btn.classList.remove("speaking");
                btn.textContent = "🔊 Listen";
            }};
            pw.speechSynthesis.speak(utter);
        }});
    }}

    // 2. 2-Way Vault Sync listener for Map & Wildlife iframes
    function readPendingOps() {{
        try {{ return JSON.parse(pw.localStorage.getItem("yt_vault_pending") || "{{}}"); }} catch (e) {{ return {{}}; }}
    }}
    function writePendingOps(obj) {{
        try {{ pw.localStorage.setItem("yt_vault_pending", JSON.stringify(obj || {{}})); }} catch (e) {{}}
    }}

    if (!pw.__ytVaultMsgBound) {{
        pw.__ytVaultMsgBound = true;
        pw.addEventListener("message", function(ev) {{
            var d = ev && ev.data;
            if (!d || d.type !== "yt_vault_op" || !d.id) return;
            var ops = readPendingOps();
            ops[d.id] = d.op === "del" ? "del" : "add";
            writePendingOps(ops);
        }});
    }}

    // Flush queued iframe Vault bookmarks into SQLite automatically when viewing GS Vault
    if (activeTab === "🔖 GS Vault") {{
        var pending = readPendingOps();
        var keys = Object.keys(pending);
        if (keys.length > 0) {{
            writePendingOps({{}});
            var pairs = keys.map(function(k) {{ return k + ":" + pending[k]; }}).join(",");
            try {{
                var targetUrl = new URL(pw.location.href);
                targetUrl.searchParams.set("tab", "vault");
                targetUrl.searchParams.set("vsync", pairs);
                pw.location.replace(targetUrl.toString());
            }} catch (e) {{}}
        }}
    }}
}})();
</script>
</body>
</html>"""
