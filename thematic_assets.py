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
}


def get_story_icon_uri(key: str) -> str:
    return _svg_data_uri(_THEMATIC_RAW_SVGS.get(key, _THEMATIC_RAW_SVGS["all"]))


def get_tab_banner_svg(key: str, size: int = 38) -> str:
    raw = _THEMATIC_RAW_SVGS.get(key, _THEMATIC_RAW_SVGS["all"])
    return raw.replace('width="36" height="36"', f'width="{size}" height="{size}"')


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

        return f"https://raw.githubusercontent.com/prakashupscnotes-rgb/pib-upsc-agent/main/{fname}"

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
        var rawCdn = "https://raw.githubusercontent.com/prakashupscnotes-rgb/pib-upsc-agent/main/" + ghFname;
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
                <button type="button" class="yt-intro-btn" id="yt-intro-sound-btn">🔇 Sound</button>
                <button type="button" class="yt-intro-btn" id="yt-intro-fs-btn">⛶ Fullscreen</button>
                <button type="button" class="yt-intro-btn skip" id="yt-intro-skip-btn">Skip Intro →</button>
            </div>
        </div>
        <div class="yt-intro-stage" id="yt-intro-stage">
            <video id="yt-launch-intro-video" autoplay muted playsinline preload="auto" disablePictureInPicture></video>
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

    function isMobileViewport() {{
        return (pw.innerWidth <= 767) || (pw.innerHeight > pw.innerWidth);
    }}

    function closeIntro() {{
        if (closed) return;
        closed = true;
        if (safetyTimer) clearTimeout(safetyTimer);
        pw.removeEventListener("resize", handleResize);
        pw.removeEventListener("orientationchange", handleResize);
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
        var playPromise = vid.play();
        if (playPromise && playPromise.catch) {{
            playPromise.catch(function() {{}});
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
        vid.muted = !vid.muted;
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

    // Safety timeout so users are never blocked if media fails to load on slow networks
    safetyTimer = setTimeout(closeIntro, 18000);
    applyResponsiveSource(false);
}})();
</script>
</body>
</html>"""
