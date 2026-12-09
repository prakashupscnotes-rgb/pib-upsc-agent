import streamlit as st
import os
import re
import time
import html
import json
import base64
import threading
import urllib.parse
import importlib
import pandas as pd
from email.utils import parsedate_to_datetime
from datetime import datetime, timedelta, timezone
import database
importlib.reload(database)
import scraper
import agent
importlib.reload(agent)
import portal_content
importlib.reload(portal_content)
import geography_atlas
importlib.reload(geography_atlas)
import media_verifier
importlib.reload(media_verifier)
import interactive_map
importlib.reload(interactive_map)
import thematic_assets
importlib.reload(thematic_assets)
import wildlife_habitat
importlib.reload(wildlife_habitat)
import defence_space_catalog
importlib.reload(defence_space_catalog)

st.set_page_config(
    page_title="You to UPSC | KEA & UPSC Current Affairs Portal",
    page_icon="🦅",
    layout="wide",
    initial_sidebar_state="collapsed"
)


def _logo_data_uri(path: str = "logo.png") -> str:
    candidate = path if os.path.exists(path) else os.path.join(os.path.dirname(os.path.abspath(__file__)), path)
    if os.path.exists(candidate):
        with open(candidate, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("ascii")
        return f"data:image/png;base64,{b64}"
    return ""


def _format_relative_time(pub_date: str, created_at: str = "") -> str:
    """Converts raw UTC/RFC-2822/PIB timestamps into clean relative strings like '2h ago'."""
    dt = None
    raw = (pub_date or "").strip()
    if raw:
        try:
            dt = parsedate_to_datetime(raw)
        except Exception:
            dt = None
        if dt is None:
            cleaned = re.sub(r"\s*by\s+PIB.*$", "", raw, flags=re.I).strip()
            cleaned = re.sub(r"^(?:Posted On:|Release ID:\s*\d+,?)\s*", "", cleaned, flags=re.I).strip()
            for fmt in ("%d %b %Y %I:%M%p", "%d %B %Y", "%B %d, %Y", "%d %b %Y", "%Y-%m-%d %H:%M:%S"):
                try:
                    dt = datetime.strptime(cleaned, fmt)
                    dt = dt.replace(tzinfo=timezone(timedelta(hours=5, minutes=30)))
                    break
                except Exception:
                    continue
    if dt is None and created_at:
        try:
            dt = datetime.strptime(str(created_at)[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        except Exception:
            dt = None
    if dt is None:
        return "Today"
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone(timedelta(hours=5, minutes=30)))
    now_utc = datetime.now(timezone.utc)
    diff_sec = max(0, int((now_utc - dt.astimezone(timezone.utc)).total_seconds()))
    if diff_sec < 300:
        return "Just now"
    if diff_sec < 3600:
        return f"{diff_sec // 60}m ago"
    if diff_sec < 86400:
        return f"{diff_sec // 3600}h ago"
    days = diff_sec // 86400
    return "1d ago" if days == 1 else f"{days}d ago"


def _clean_source_short(source_name: str) -> str:
    s = (source_name or "PIB").strip()
    if "PIB" in s:
        return "PIB"
    if "Karnataka" in s:
        return "Karnataka"
    if "Hindu Editorial" in s:
        return "Hindu Editorial"
    if "Hindu" in s:
        return "The Hindu"
    if "Express" in s:
        return "Indian Express"
    if "Mann Ki Baat" in s:
        return "Mann Ki Baat"
    if "PM India" in s:
        return "PM India"
    return s


def _fmt_card_html(txt: str) -> str:
    """Escapes card text safely for HTML while rendering **bold** and *italic* markdown markers."""
    safe = html.escape(str(txt or ""))
    safe = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", safe)
    safe = re.sub(r"\*(.+?)\*", r"<i>\1</i>", safe)
    return safe


def _embed_html(markup: str, height: int = 1, hidden: bool = False):
    """Uses Streamlit 1.56+ st.iframe when available to avoid st.components.v1.html deprecation warnings."""
    if hidden:
        st.markdown('<span class="hidden-bridge-anchor"></span>', unsafe_allow_html=True)
    if hasattr(st, "iframe"):
        st.iframe(markup, width="stretch", height=max(1, int(height)))
    else:
        st.components.v1.html(markup, height=0 if hidden else int(height), scrolling=False)


# Initialize SQLite & Live Habit State
database.init_db()
habit_state = database.get_daily_habit_state()
vault_ids = habit_state["vault_ids"]
mastered_ids = habit_state["mastered_ids"]
quota_count = habit_state["quota_count"]
quota_target = habit_state["quota_target"]
streak_days = habit_state["streak_days"]

# Core Study Tabs (ONE unified Zepto-Style Bento Card Navigation Bar; Vault, Ops & Shorts moved to top header)
CORE_TABS = [
    ("🏛️ All Updates", "all", "All Feed", "Live Feed", "linear-gradient(155deg, #ffffff 0%, #dbeafe 100%)", "#93c5fd", "linear-gradient(155deg, #eff6ff 0%, #bfdbfe 100%)", "#2563eb", "#1d4ed8"),
    ("🏛️ Polity", "polity", "Polity", "GS-II Law", "linear-gradient(155deg, #ffffff 0%, #e0e7ff 100%)", "#a5b4fc", "linear-gradient(155deg, #eef2ff 0%, #c7d2fe 100%)", "#4338ca", "#3730a3"),
    ("🚀 Sci & Tech", "scitech", "Sci & Tech", "ISRO Tech", "linear-gradient(155deg, #ffffff 0%, #cffafe 100%)", "#67e8f9", "linear-gradient(155deg, #ecfeff 0%, #a5f3fc 100%)", "#0284c7", "#0369a1"),
    ("🌐 International", "world", "World Affairs", "Global IR", "linear-gradient(155deg, #ffffff 0%, #e0f2fe 100%)", "#7dd3fc", "linear-gradient(155deg, #f0f9ff 0%, #bae6fd 100%)", "#0369a1", "#075985"),
    ("🐾 Wildlife", "wildlife", "Wildlife", "Eco IUCN", "linear-gradient(155deg, #ffffff 0%, #d1fae5 100%)", "#6ee7b7", "linear-gradient(155deg, #ecfdf5 0%, #a7f3d0 100%)", "#059669", "#047857"),
    ("🟡 Karnataka", "kea", "Karnataka", "KEA PYQ", "linear-gradient(155deg, #ffffff 0%, #fef3c7 100%)", "#fcd34d", "linear-gradient(155deg, #fef3c7 0%, #fde68a 100%)", "#d97706", "#b45309"),
    ("🗺️ Maps", "maps", "Ramsar & Maps", "Live Map", "linear-gradient(155deg, #ffffff 0%, #ccfbf1 100%)", "#5eead4", "linear-gradient(155deg, #f0fdfa 0%, #99f6e4 100%)", "#0d9488", "#0f766e"),
    ("📚 Static Core", "static", "Static Core", "Core Book", "linear-gradient(155deg, #ffffff 0%, #fee2e2 100%)", "#fca5a5", "linear-gradient(155deg, #fee2e2 0%, #fecaca 100%)", "#dc2626", "#b91c1c"),
    ("📝 Practice Quiz", "quiz", "Daily Quiz", "PYQ Quiz", "linear-gradient(155deg, #ffffff 0%, #ecfccb 100%)", "#bef264", "linear-gradient(155deg, #ecfccb 0%, #d9f99d 100%)", "#65a30d", "#4d7c0f"),
    ("🧠 Static Recall", "recall", "CA Static Recall", "Recall Drill", "linear-gradient(155deg, #ffffff 0%, #f3e8ff 100%)", "#c084fc", "linear-gradient(155deg, #faf5ff 0%, #e9d5ff 100%)", "#7e22ce", "#6b21a8"),
]


def _sibling_hblock_selectors(anchor_cls: str) -> list:
    """Matches Streamlit stHorizontalBlock both directly and when wrapped inside stLayoutWrapper (Streamlit 1.67+)."""
    anchors = (
        f"div.stElementContainer:has(.{anchor_cls})",
        f"div[data-testid='stLayoutWrapper']:has(.{anchor_cls})",
    )
    targets = (
        "div[data-testid='stHorizontalBlock']",
        "div[data-testid='stLayoutWrapper'] > div[data-testid='stHorizontalBlock']",
    )
    return [f"{a} + {t}" for a in anchors for t in targets]


def _sel(parents: list, suffix: str = "") -> str:
    return ", ".join(f"{p}{suffix}" for p in parents)


_HDR_PARENTS = _sibling_hblock_selectors("hdr-bar-anchor")
_NAV_PARENTS = _sibling_hblock_selectors("nav-tabs-anchor")
_SHORTS_CTRL_PARENTS = _sibling_hblock_selectors("shorts-ctrl-anchor")

_SHORTS_CTRL_ROW_SEL = _sel(_SHORTS_CTRL_PARENTS)
_SHORTS_CTRL_COL_SEL = _sel(_SHORTS_CTRL_PARENTS, " > div[data-testid='stColumn']")

_HDR_ROW_SEL = _sel(_HDR_PARENTS)
_HDR_COL_SEL = _sel(_HDR_PARENTS, " > div[data-testid='stColumn']")
_HDR_COL1_SEL = _sel(_HDR_PARENTS, " > div[data-testid='stColumn']:first-child")
_HDR_BTN_SEL = _sel(_HDR_PARENTS, " button")

_NAV_ROW_SEL = _sel(_NAV_PARENTS)
_NAV_COL_SEL = _sel(_NAV_PARENTS, " > div[data-testid='stColumn']")
_NAV_STBTN_SEL = _sel(_NAV_PARENTS, " div[data-testid='stButton']")
_NAV_BTN_SEL = _sel(_NAV_PARENTS, " button")
_NAV_BTN_HOVER_SEL = _sel(_NAV_PARENTS, " button:hover")
_NAV_BTN_DIV_SEL = _sel(_NAV_PARENTS, " button > div")
_NAV_BTN_TEXT_SEL = _sel(_NAV_PARENTS, " button [data-testid='stMarkdownContainer'], ") + _sel(_NAV_PARENTS, " button [data-testid='stMarkdownEllipsis'], ") + _sel(_NAV_PARENTS, " button p")
_NAV_BTN_P_SEL = _sel(_NAV_PARENTS, " button p")
_NAV_BTN_BEFORE_SEL = _sel(_NAV_PARENTS, " button::before")
_NAV_BTN_AFTER_SEL = _sel(_NAV_PARENTS, " button::after")

_tab_css_rules = []
for _idx, (_, _svg_key, _, _badge_txt, _bg_idle, _bd_idle, _bg_act, _bd_act, _badge_col) in enumerate(CORE_TABS, 1):
    _uri = thematic_assets.get_zepto_card_art_uri(_svg_key)
    _col_btn = _sel(_NAV_PARENTS, f" > div[data-testid='stColumn']:nth-child({_idx}) button")
    _col_before = _sel(_NAV_PARENTS, f" > div[data-testid='stColumn']:nth-child({_idx}) button::before")
    _col_after = _sel(_NAV_PARENTS, f" > div[data-testid='stColumn']:nth-child({_idx}) button::after")
    _col_active = _sel(_NAV_PARENTS, f" > div[data-testid='stColumn']:nth-child({_idx}) button:is([kind='primary'], [data-testid='stBaseButton-primary'])")
    _tab_css_rules.append(f"""
    {_col_btn} {{
        background: {_bg_idle} !important;
        border: 1.5px solid {_bd_idle} !important;
    }}
    {_col_before} {{
        content: "{_badge_txt}" !important;
        color: {_badge_col} !important;
        border-color: {_bd_idle} !important;
    }}
    {_col_after} {{
        background: url("{_uri}") center/contain no-repeat !important;
    }}
    {_col_active} {{
        background: {_bg_act} !important;
        border: 2.5px solid {_bd_act} !important;
        box-shadow: 0 0 0 3px {_bd_idle}66, 0 8px 18px rgba(15, 23, 42, 0.14) !important;
        transform: translateY(-3px) !important;
    }}""")
_tab_css_blob = "\n".join(_tab_css_rules)

# Global Responsive Layout, Single Colorful Tab Bar (Image Above Label), Header Controls & HD Imagery CSS
st.markdown(f"""
<style>
    * {{ box-sizing: border-box; }}
    html, body, .stApp, [data-testid="stAppViewContainer"] {{
        background: #f8fafc;
        max-width: 100vw !important;
        overflow-x: hidden !important;
    }}
    .block-container {{
        padding-top: 0.65rem !important;
        padding-bottom: 2.2rem !important;
        padding-left: clamp(0.75rem, 2.5vw, 2.2rem) !important;
        padding-right: clamp(0.75rem, 2.5vw, 2.2rem) !important;
        max-width: 1220px !important;
    }}
    header[data-testid="stHeader"] {{
        background: transparent !important;
        height: 2.1rem !important;
    }}
    img {{ max-width: 100% !important; height: auto !important; }}
    iframe, div[data-testid="stIFrame"], div[data-testid="stIFrame"] > iframe {{
        width: 100% !important;
        max-width: 100% !important;
    }}

    /* 1. Compact Header Strip (Brand + Streak + YouTube alongside Vault, Ops & Shorts Controls) */
    {_HDR_ROW_SEL} {{
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 7px 12px !important;
        margin-bottom: 10px !important;
        box-shadow: 0 2px 10px rgba(15, 23, 42, 0.05);
        align-items: center !important;
        gap: 8px !important;
    }}
    .yt-brand-inline {{
        display: flex;
        align-items: center;
        gap: 8px;
        flex-wrap: nowrap;
    }}
    .yt-logo-sm {{
        width: 34px;
        height: 34px;
        border-radius: 50%;
        object-fit: cover;
        border: 2px solid #f59e0b;
        flex-shrink: 0;
    }}
    .yt-title-sm {{
        font-size: 1.08rem !important;
        font-weight: 900 !important;
        color: #0f172a !important;
        margin: 0 !important;
        padding: 0 !important;
        line-height: 1.15 !important;
        white-space: nowrap !important;
    }}
    .yt-sync-pill {{
        background: #dcfce7;
        color: #166534;
        font-size: 0.68rem;
        font-weight: 700;
        padding: 2px 7px;
        border-radius: 999px;
        white-space: nowrap;
    }}
    .streak-badge {{
        background: #fff7ed;
        color: #c2410c;
        border: 1px solid #fed7aa;
        font-size: 0.72rem;
        font-weight: 800;
        padding: 3px 8px;
        border-radius: 999px;
        white-space: nowrap;
    }}
    .yt-cta-inline {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 100%;
        min-height: 36px;
        background: #f59e0b;
        color: #0f172a !important;
        padding: 5px 10px;
        border-radius: 999px;
        font-weight: 800;
        font-size: 0.78rem;
        text-decoration: none !important;
        white-space: nowrap;
    }}
    {_HDR_BTN_SEL} {{
        min-height: 36px !important;
        padding: 4px 10px !important;
        border-radius: 999px !important;
        font-size: 0.78rem !important;
        font-weight: 800 !important;
        white-space: nowrap !important;
        text-decoration: none !important;
    }}

    /* 2. Zepto-Style Bento Subject Card Strip (Desktop 5x2 grid -> Tablet/Mobile 2x5 symmetrical grid) */
    {_NAV_ROW_SEL} {{
        display: grid !important;
        grid-template-columns: repeat(5, minmax(0, 1fr)) !important;
        gap: 8px !important;
        padding: 4px 2px 12px 2px !important;
    }}
    {_NAV_COL_SEL} {{
        width: 100% !important;
        min-width: 0 !important;
        max-width: none !important;
        flex: none !important;
    }}
    {_NAV_STBTN_SEL} {{
        width: 100% !important;
    }}
    {_NAV_BTN_SEL} {{
        position: relative !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: flex-start !important;
        justify-content: space-between !important;
        gap: 5px !important;
        padding: 8px 10px 8px 10px !important;
        min-height: 86px !important;
        width: 100% !important;
        border-radius: 16px !important;
        overflow: hidden !important;
        text-align: left !important;
        white-space: normal !important;
        text-decoration: none !important;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.06) !important;
        transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease !important;
    }}
    {_NAV_BTN_HOVER_SEL} {{
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 18px rgba(15, 23, 42, 0.12) !important;
    }}
    {_NAV_BTN_DIV_SEL} {{
        order: 1 !important;
        position: relative !important;
        z-index: 3 !important;
        width: 100% !important;
        display: flex !important;
        justify-content: flex-start !important;
    }}
    {_NAV_BTN_TEXT_SEL} {{
        overflow: visible !important;
        text-overflow: clip !important;
        white-space: normal !important;
        max-width: 100% !important;
    }}
    {_NAV_BTN_P_SEL} {{
        font-size: 0.80rem !important;
        font-weight: 900 !important;
        color: #0f172a !important;
        text-align: left !important;
        margin: 0 !important;
        line-height: 1.15 !important;
        letter-spacing: -0.15px !important;
        text-decoration: none !important;
    }}
    {_NAV_BTN_BEFORE_SEL} {{
        order: 2 !important;
        position: relative !important;
        z-index: 3 !important;
        margin-top: auto !important;
        display: inline-block !important;
        background: rgba(255, 255, 255, 0.94) !important;
        border: 1px solid rgba(15, 23, 42, 0.10) !important;
        border-radius: 999px !important;
        padding: 1.5px 6px !important;
        font-size: 0.56rem !important;
        font-weight: 800 !important;
        line-height: 1.25 !important;
        white-space: nowrap !important;
        max-width: calc(100% - 38px) !important;
        overflow: hidden !important;
        text-overflow: ellipsis !important;
    }}
    {_NAV_BTN_AFTER_SEL} {{
        content: "" !important;
        position: absolute !important;
        right: 3px !important;
        bottom: 3px !important;
        width: 44px !important;
        height: 44px !important;
        pointer-events: none !important;
        z-index: 1 !important;
        filter: drop-shadow(0 3px 6px rgba(15, 23, 42, 0.16)) !important;
    }}
    {_tab_css_blob}

    /* 3. Tab Hero Banner with Thematic Emblem */
    .tab-hero-strip {{
        display: flex;
        align-items: center;
        gap: 12px;
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-left: 5px solid #2563eb;
        border-radius: 12px;
        padding: 10px 14px;
        margin: 4px 0 12px 0;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }}
    .tab-hero-title {{ margin: 0; font-size: 1.1rem; font-weight: 900; color: #0f172a; }}
    .tab-hero-sub {{ margin: 2px 0 0 0; font-size: 0.82rem; color: #475569; }}

    /* 4. Full-Fit HD Framing (object-fit: contain so animals & maps never crop!) & Lightbox Modal */
    .hd-photo-frame {{
        position: relative;
        width: 100%;
        height: auto;
        border-radius: 14px;
        overflow: hidden;
        border: 1px solid #cbd5e1;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.10);
        background: #0b1324;
        margin-bottom: 8px;
        display: flex;
        flex-direction: column;
    }}
    .hd-photo-frame img {{
        width: 100% !important;
        height: 245px !important;
        max-height: 265px !important;
        object-fit: contain !important;
        object-position: center center !important;
        background: radial-gradient(circle at center, #1e293b 0%, #090d16 100%);
        image-rendering: -webkit-optimize-contrast !important;
        display: block;
    }}
    .hd-photo-overlay {{
        position: static;
        padding: 8px 12px;
        background: #0f172a;
        border-top: 1px solid rgba(255, 255, 255, 0.10);
        color: #f8fafc;
        font-size: 0.82rem;
        font-weight: 800;
    }}
    .hd-lightbox-box {{
        background: #0f172a;
        border: 2px solid #10b981;
        border-radius: 16px;
        padding: 16px;
        margin: 8px 0 18px 0;
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.25);
        color: #f8fafc;
    }}
    .hd-lightbox-box img {{
        width: 100% !important;
        max-height: 540px !important;
        object-fit: contain !important;
        image-rendering: -webkit-optimize-contrast !important;
        border-radius: 12px;
        background: #020617;
    }}

    /* 5. Quota Progress Bar & Feed Cards */
    .quota-wrap {{
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 9px 14px;
        margin: 4px 0 14px 0;
    }}
    .quota-top {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 0.84rem;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 6px;
    }}
    .quota-track {{ width: 100%; height: 8px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }}
    .quota-fill {{
        height: 100%;
        background: linear-gradient(90deg, #f59e0b 0%, #10b981 100%);
        border-radius: 999px;
        transition: width 0.35s ease;
    }}
    .card-meta-row {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 6px;
        margin-bottom: 6px;
    }}
    .gs-badge {{
        display: inline-block;
        padding: 3px 10px;
        border-radius: 999px;
        font-weight: 800;
        font-size: 0.74rem;
        background: #e0e7ff;
        color: #3730a3;
        margin-right: 5px;
    }}
    .src-badge {{
        display: inline-block;
        padding: 3px 10px;
        border-radius: 999px;
        font-weight: 700;
        font-size: 0.74rem;
        background: #fee2e2;
        color: #991b1b;
    }}
    .pyq-badge {{
        display: inline-block;
        padding: 3px 10px;
        border-radius: 999px;
        font-weight: 800;
        font-size: 0.72rem;
        background: #fef3c7;
        color: #92400e;
        border: 1px solid #fcd34d;
        margin-right: 5px;
    }}
    .rel-time {{ font-size: 0.75rem; font-weight: 600; color: #64748b; }}
    .trap-box {{
        background: #fffbeb;
        border-left: 4px solid #f59e0b;
        border-radius: 8px;
        padding: 10px 14px;
        font-size: 0.88rem;
        color: #1e293b;
        line-height: 1.55;
        margin: 6px 0;
    }}
    .fodder-box {{
        background: #f0fdf4;
        border-left: 4px solid #10b981;
        border-radius: 8px;
        padding: 10px 14px;
        font-size: 0.88rem;
        color: #1e293b;
        line-height: 1.55;
        margin: 6px 0;
    }}
    .inline-mcq-card {{
        background: #eff6ff;
        border: 1px solid #bfdbfe;
        border-left: 5px solid #2563eb;
        border-radius: 12px;
        padding: 14px 16px;
        margin: 10px 0 12px 0;
    }}
    .story-slide-card {{
        background: #ffffff;
        border: 1px solid #cbd5e1;
        border-radius: 16px;
        padding: 16px;
        box-shadow: 0 6px 20px rgba(15, 23, 42, 0.08);
        margin-bottom: 14px;
    }}
    .story-progress-bars {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; margin-bottom: 12px; }}
    .story-seg {{ height: 4px; border-radius: 999px; background: #e2e8f0; }}
    .story-seg.done {{ background: #f59e0b; }}
    .caught-up-card {{
        background: linear-gradient(135deg, #ecfdf5 0%, #eff6ff 100%);
        border: 1px solid #a7f3d0;
        border-radius: 14px;
        padding: 20px;
        text-align: center;
        margin: 16px 0;
    }}
    .static-card, .species-card, .atlas-card {{
        background: #ffffff;
        border-radius: 14px;
        padding: 16px;
        box-shadow: 0 3px 12px rgba(15, 23, 42, 0.05);
        border-top: 4px solid #f59e0b;
        margin-bottom: 14px;
    }}

    /* Tablet & Mobile Responsive Rules (Balanced 2-Col Zepto Bento Grid + Full-Fit Photos + Compact Header Row) */
    @media (max-width: 1080px) {{
        {_NAV_ROW_SEL} {{
            grid-template-columns: repeat(5, minmax(0, 1fr)) !important;
            gap: 8px !important;
        }}
    }}
    @media (max-width: 768px) {{
        .yt-sync-pill {{ display: none; }}
        .hd-photo-frame img {{ height: 215px !important; max-height: 235px !important; }}
        .yt-logo-sm {{ width: 30px !important; height: 30px !important; }}
        .yt-title-sm {{ font-size: 0.96rem !important; }}
        .yt-brand-inline {{ justify-content: space-between !important; width: 100% !important; min-height: 34px !important; padding: 2px 0 !important; margin: 0 !important; }}
        {_HDR_ROW_SEL} {{
            display: grid !important;
            grid-template-columns: 1.32fr 0.80fr 0.96fr 1.12fr !important;
            grid-template-rows: auto auto !important;
            row-gap: 10px !important;
            column-gap: 5px !important;
            padding: 9px 9px !important;
        }}
        {_HDR_COL_SEL} {{
            width: 100% !important;
            min-width: 0 !important;
            height: auto !important;
            flex: none !important;
        }}
        {_HDR_COL1_SEL} {{
            grid-column: 1 / -1 !important;
            min-height: 34px !important;
        }}
        {_HDR_COL1_SEL} * {{
            margin-bottom: 0 !important;
        }}
        {_HDR_BTN_SEL},
        .yt-cta-inline {{
            font-size: 0.69rem !important;
            padding: 4px 4px !important;
            min-height: 32px !important;
        }}
        {_HDR_BTN_SEL} * {{
            overflow: visible !important;
            text-overflow: clip !important;
        }}
        {_NAV_ROW_SEL} {{
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
            gap: 7px !important;
        }}
        {_NAV_BTN_SEL} {{
            min-height: 78px !important;
            padding: 8px 9px 7px 9px !important;
        }}
        {_NAV_BTN_P_SEL} {{
            font-size: 0.76rem !important;
        }}
        {_NAV_BTN_BEFORE_SEL} {{
            font-size: 0.54rem !important;
            padding: 1.5px 5px !important;
            max-width: calc(100% - 36px) !important;
        }}
        {_NAV_BTN_AFTER_SEL} {{
            width: 42px !important;
            height: 42px !important;
            right: 3px !important;
            bottom: 3px !important;
        }}
        div[data-testid="stHorizontalBlock"]:has(img, .static-card, .species-card, .atlas-card, .hd-photo-frame) > div[data-testid="stColumn"] {{
            flex: 1 1 100% !important;
            min-width: 100% !important;
        }}
        {_SHORTS_CTRL_ROW_SEL} {{
            flex-wrap: wrap !important;
            gap: 6px !important;
        }}
        {_SHORTS_CTRL_COL_SEL} {{
            flex: 1 1 100% !important;
            min-width: 100% !important;
            width: 100% !important;
        }}
        iframe, div[data-testid="stIFrame"], div[data-testid="stIFrame"] > iframe,
        div.stElementContainer:has(iframe), div[data-testid="stLayoutWrapper"]:has(iframe) {{
            width: 100% !important;
            max-width: 100% !important;
            min-width: 0 !important;
        }}
        [data-testid="stPills"], [data-testid="stPills"] > div {{
            max-width: 100% !important;
            flex-wrap: wrap !important;
        }}
        iframe:not([height="1"]):not([height="0"]) {{
            height: 530px !important;
            min-height: 480px !important;
        }}
        {_sel(_sibling_hblock_selectors("shorts-frame-anchor"), " iframe")},
        div.stElementContainer:has(.shorts-frame-anchor) + div[data-testid="stLayoutWrapper"] iframe,
        div[data-testid="stLayoutWrapper"]:has(.shorts-frame-anchor) + div[data-testid="stLayoutWrapper"] iframe,
        div.stElementContainer:has(.shorts-frame-anchor) + div iframe {{
            height: clamp(470px, 71dvh, 580px) !important;
            min-height: 460px !important;
        }}
    }}
    div.stElementContainer:has(.hidden-bridge-anchor),
    div[data-testid="stLayoutWrapper"]:has(.hidden-bridge-anchor),
    div.stElementContainer:has(.hidden-bridge-anchor) + div,
    div.stElementContainer:has(.hidden-bridge-anchor) + div[data-testid="stLayoutWrapper"],
    div[data-testid="stLayoutWrapper"]:has(.hidden-bridge-anchor) + div,
    div[data-testid="stLayoutWrapper"]:has(.hidden-bridge-anchor) + div[data-testid="stLayoutWrapper"],
    div.stElementContainer:has(.hidden-bridge-anchor) + div iframe,
    div[data-testid="stLayoutWrapper"]:has(.hidden-bridge-anchor) + div iframe,
    iframe[height="1"],
    iframe[height="0"] {{
        position: fixed !important;
        left: -9999px !important;
        width: 1px !important;
        height: 1px !important;
        min-height: 1px !important;
        max-height: 1px !important;
        margin: 0 !important;
        padding: 0 !important;
        opacity: 0 !important;
        border: 0 !important;
        pointer-events: none !important;
    }}
</style>
""", unsafe_allow_html=True)


# Twice-Daily Background Worker (08:00 AM & 08:00 PM IST)
def start_cloud_background_monitor():
    def monitor_loop():
        time.sleep(5)
        try:
            import main
            while True:
                main.run_twice_daily_slot_if_due()
                time.sleep(1800)
        except Exception as ex:
            print(f"[Cloud Monitor] Notice: {ex}")

    if not hasattr(st, "_pib_cloud_monitor_started"):
        st._pib_cloud_monitor_started = True
        worker = threading.Thread(target=monitor_loop, daemon=True, name="PIBCloudWorker")
        worker.start()


start_cloud_background_monitor()

# App Navigation, Shorts Mode & Popup Toggle Session States
if "active_nav_tab" not in st.session_state:
    st.session_state["active_nav_tab"] = st.session_state.get("active_tab", "🏛️ All Updates")
if "active_tab" not in st.session_state:
    st.session_state["active_tab"] = st.session_state["active_nav_tab"]
if "shorts_mode" not in st.session_state:
    st.session_state["shorts_mode"] = False
if "open_traps" not in st.session_state:
    st.session_state["open_traps"] = set()
if "open_fodder" not in st.session_state:
    st.session_state["open_fodder"] = set()
if "mcq_answers" not in st.session_state:
    st.session_state["mcq_answers"] = {}
if "open_wildlife_mcqs" not in st.session_state:
    st.session_state["open_wildlife_mcqs"] = set()
if "open_ramsar_mcqs" not in st.session_state:
    st.session_state["open_ramsar_mcqs"] = set()
if "open_st_mcqs" not in st.session_state:
    st.session_state["open_st_mcqs"] = set()
if "open_river_mcqs" not in st.session_state:
    st.session_state["open_river_mcqs"] = set()
if "open_full_news" not in st.session_state:
    st.session_state["open_full_news"] = set()
if "open_recall_answers" not in st.session_state:
    st.session_state["open_recall_answers"] = set()

active_tab = st.session_state["active_nav_tab"]
st.markdown(thematic_assets.get_tab_cursor_css(active_tab), unsafe_allow_html=True)
_embed_html(thematic_assets.get_click_feedback_bridge_html(active_tab), height=1, hidden=True)

# Responsive Full-Screen / Mobile-Ratio Launch Video Overlay (plays once per page load / F5 / replay)
if not st.session_state.get("_intro_dispatched"):
    st.session_state["_intro_dispatched"] = True
    _embed_html(
        thematic_assets.get_launch_intro_overlay_html(st.session_state.get("_intro_replay_nonce", "")),
        height=1,
        hidden=True,
    )

# =========================================================================
# 1. COMPACT TOP HEADER BAR (Brand, Streak, Vault, Ops, Shorts & YouTube)
# =========================================================================
_logo_src = _logo_data_uri("logo.png")
_logo_html = f'<img src="{_logo_src}" class="yt-logo-sm" alt="You to Upsc" />' if _logo_src else '<span>🦅</span>'

st.markdown('<span class="hdr-bar-anchor"></span>', unsafe_allow_html=True)
hdr_brand, hdr_vault, hdr_ops, hdr_shorts, hdr_yt = st.columns([4.7, 1.15, 0.85, 1.05, 1.05])
with hdr_brand:
    st.markdown(f"""
    <div class="yt-brand-inline">
        <div style="display:inline-flex;align-items:center;gap:8px;min-width:0;">
            {_logo_html}
            <span class="yt-title-sm">{portal_content.CHANNEL_NAME}</span>
        </div>
        <div style="display:inline-flex;align-items:center;gap:6px;flex-shrink:0;">
            <span class="yt-sync-pill">⚡ 8AM/8PM Auto</span>
            <span class="streak-badge">🔥 {streak_days}d Streak</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
with hdr_vault:
    if st.button(f"🔖 Vault ({len(vault_ids)})", key="hdr_vault_btn", type="primary" if active_tab == "🔖 GS Vault" else "secondary", width="stretch"):
        st.session_state["shorts_mode"] = False
        st.session_state["active_nav_tab"] = "🔖 GS Vault"
        st.session_state["active_tab"] = "🔖 GS Vault"
        st.rerun()
with hdr_ops:
    if st.button("🛡️ Ops", key="hdr_ops_btn", type="primary" if active_tab == "🛡️ Overhead Flow Path" else "secondary", width="stretch"):
        st.session_state["shorts_mode"] = False
        st.session_state["active_nav_tab"] = "🛡️ Overhead Flow Path"
        st.session_state["active_tab"] = "🛡️ Overhead Flow Path"
        st.rerun()
with hdr_shorts:
    if st.button("✖ Exit Shorts" if st.session_state["shorts_mode"] else "🎬 Shorts", key="hdr_shorts_btn", type="primary" if st.session_state["shorts_mode"] else "secondary", width="stretch"):
        st.session_state["shorts_mode"] = not st.session_state["shorts_mode"]
        st.rerun()
with hdr_yt:
    st.markdown(f'<a href="{portal_content.CHANNEL_URL}" target="_blank" class="yt-cta-inline">▶ YouTube</a>', unsafe_allow_html=True)

# =========================================================================
# 2. HIDDEN COLLAPSED SIDEBAR (Advanced Filters & Manual Sync)
# =========================================================================
st.sidebar.markdown(f"### 🦅 {portal_content.CHANNEL_NAME}")
st.sidebar.caption(f"{portal_content.CHANNEL_HANDLE} • Advanced Wire Controls")

if st.sidebar.button("🎬 Replay Launch Intro", width="stretch"):
    st.session_state["_intro_replay_nonce"] = f"r_{int(time.time() * 1000)}"
    st.session_state["_intro_dispatched"] = False
    st.rerun()

if st.sidebar.button("🔄 Fetch Latest News Now", width="stretch"):
    with st.spinner("Scanning PIB, PM India, The Hindu, Express & Karnataka..."):
        try:
            import main
            res = main.run_pipeline(force=True)
            st.sidebar.success(f"Synced cleanly! New unique dispatches: {res.get('processed', 0)}")
            st.rerun()
        except Exception as e:
            st.sidebar.warning(f"Fetch notice: {e}")

source_options = [
    "All Sources",
    "PIB (Official)",
    "PM India (Visits & Cabinet)",
    "Mann Ki Baat (PM Address)",
    "Karnataka State News",
    "The Hindu",
    "Indian Express",
    "The Hindu Editorial"
]
source_choice = st.sidebar.selectbox("📡 Source", source_options, key="filter_source")
active_source_query = None if source_choice == "All Sources" else source_choice

today = datetime.now()
recent_dates = [(today - timedelta(days=i)).strftime("%d %b %Y") for i in range(5)]
date_options = ["All Dates"] + recent_dates + ["Monthly Address"]
date_choice = st.sidebar.selectbox("📅 Date", date_options, key="filter_date")
active_date_query = None if date_choice == "All Dates" else date_choice

search_term = st.sidebar.text_input("🔍 Keyword / Scheme", placeholder="e.g. Delimitation, RAPP, KKRDB...", key="filter_search")

if st.sidebar.button("🧹 Reset Filters", width="stretch"):
    st.session_state["filter_source"] = "All Sources"
    st.session_state["filter_date"] = "All Dates"
    st.session_state["filter_search"] = ""
    st.rerun()

if st.sidebar.button("🧼 Clean DB Duplicates", width="stretch"):
    removed = database.deduplicate_all()
    st.sidebar.info(f"Removed {removed} duplicate row(s).")
    if removed > 0:
        st.rerun()

st.sidebar.markdown("---")
st.sidebar.caption("⏱️ Auto-Extract: 08:00 AM & 08:00 PM IST")


# =========================================================================
# 3. SHORTS / EXPLAINER PRESENTATION MODE (Hides Chrome for Short Recording)
# =========================================================================
def _resolve_browser_img_src(img_url: str) -> str:
    """Resolves local static/root assets cleanly to inline data URIs alongside HTTPS URLs."""
    raw = (img_url or "").strip()
    if raw and not raw.lower().startswith(("http://", "https://", "data:")):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        for cand in (raw, os.path.join(base_dir, raw), os.path.join(base_dir, os.path.basename(raw))):
            if os.path.exists(cand) and os.path.isfile(cand):
                ext = os.path.splitext(cand)[1].lower().lstrip(".") or "jpeg"
                mime = "png" if ext == "png" else "jpeg"
                with open(cand, "rb") as fh:
                    return f"data:image/{mime};base64," + base64.b64encode(fh.read()).decode("ascii")
    return media_verifier.ensure_https_image(raw)


def _render_shorts_explainer_studio():
    st.markdown('<span class="shorts-ctrl-anchor"></span>', unsafe_allow_html=True)
    ctrl1, ctrl2 = st.columns([2, 1])
    with ctrl1:
        deck_choice = st.pills(
            "Select YouTube Shorts / Explainer Deck:",
            ["Current Affairs Dispatches", "Wildlife & Forest HD", "India Ramsar Wetlands"],
            default="Wildlife & Forest HD",
            key="shorts_deck_pick"
        )
    with ctrl2:
        pace_sec = st.select_slider("Auto-Advance Pace (Seconds):", options=[4, 6, 8, 12], value=6, key="shorts_pace")

    slides_payload = []
    if deck_choice == "Wildlife & Forest HD":
        for sp in portal_content.SPECIES_IN_NEWS:
            hd = _resolve_browser_img_src(media_verifier.fetch_wikipedia_hd_original(sp.get("wiki_title", sp["name"]), sp["image_url"]))
            slides_payload.append({
                "badge": f"IUCN: {sp['iucn_status']} · {sp['wpa_schedule']}",
                "pyq": sp.get("pyq_tag", "UPSC Wildlife Focus"),
                "title": sp["name"],
                "sub": sp["scientific_name"],
                "body": sp["why_in_news"],
                "hook": f"Habitat: {sp['protected_areas']}",
                "img": hd,
            })
    elif deck_choice == "India Ramsar Wetlands":
        for rs in geography_atlas.INDIA_RAMSAR_SITES:
            hd = _resolve_browser_img_src(media_verifier.fetch_wikipedia_hd_original(rs["animal_wiki"]))
            slides_payload.append({
                "badge": f"RAMSAR · {rs['state']} · IUCN: {rs['iucn']}",
                "pyq": rs.get("pyq_tag", "UPSC Ramsar Focus"),
                "title": f"{rs['name']}",
                "sub": f"Flagship Species: {rs['animal_name']} ({rs['animal_scientific']})",
                "body": rs["unique_features"],
                "hook": rs["animal_note"],
                "img": hd,
            })
    else:
        for art in database.get_recent_articles(limit=12):
            hd = _resolve_browser_img_src(art.get("image_url") or "")
            slides_payload.append({
                "badge": f"{art.get('gs_paper', 'GS-2')} · {_clean_source_short(art.get('source_name', 'PIB'))}",
                "pyq": art.get("subject_group", "Current Affairs"),
                "title": art.get("title", ""),
                "sub": _format_relative_time(art.get("published_date", ""), art.get("created_at", "")),
                "body": art.get("short_summary", ""),
                "hook": art.get("mains_pointer", ""),
                "img": hd,
            })

    slides_json = json.dumps(slides_payload, ensure_ascii=False).replace("</", "<\\/")
    shorts_html = f"""<!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8"/>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no"/>
    <style>
      * {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}
      html, body {{
        margin: 0;
        padding: 0;
        width: 100%;
        height: 100%;
        overflow: hidden;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        background: transparent;
        color: #f8fafc;
      }}
      body {{
        padding: 4px 0;
        display: flex;
        align-items: stretch;
        justify-content: center;
      }}
      .studio-stage {{
        position: relative;
        width: 100%;
        max-width: 440px;
        height: 100%;
        background: #0f172a;
        border: 2px solid #f59e0b;
        border-radius: 20px;
        overflow: hidden;
        box-shadow: 0 18px 46px rgba(0,0,0,0.55);
        display: flex;
        flex-direction: column;
      }}
      .seg-row {{ flex: 0 0 auto; display:grid; gap:4px; padding:8px 12px 4px 12px; position:relative; z-index:7; }}
      .seg {{ height:3.5px; border-radius:999px; background:#334155; }}
      .seg.on {{ background:#f59e0b; }}
      .top-tag-bar {{
        flex: 0 0 auto;
        display:flex; justify-content:space-between; align-items:center;
        padding:2px 12px 6px 12px; font-size:11px; font-weight:800; color:#fde047;
        position: relative; z-index: 7;
      }}
      .hero-box {{
        flex: 0 0 clamp(148px, 32vh, 248px);
        position:relative; width:100%; background:#020617; overflow:hidden;
      }}
      .hero-box img {{ width:100%; height:100%; object-fit:contain; object-position:center; background:#020617; image-rendering:-webkit-optimize-contrast; display:block; }}
      .hero-grad {{ position:absolute; inset:auto 0 0 0; height:64px; background:linear-gradient(180deg, transparent, #0f172a); }}
      .content-box {{
        flex: 1 1 auto;
        min-height: 0;
        overflow-y: auto;
        padding: 4px 15px 8px 15px;
        scrollbar-width: thin;
      }}
      .pill {{ display:inline-block; padding:2.5px 8px; border-radius:999px; font-size:10.5px; font-weight:800; margin:0 5px 5px 0; }}
      .p-red {{ background:#ef4444; color:#fff; }}
      .p-gold {{ background:#fef3c7; color:#92400e; }}
      .title {{ font-size:18px; font-weight:900; line-height:1.2; margin:3px 0; color:#ffffff; }}
      .sub {{ font-size:11.5px; font-style:italic; color:#38bdf8; margin-bottom:6px; font-weight:600; }}
      .body {{ font-size:12.8px; line-height:1.45; color:#e2e8f0; margin-bottom:8px; }}
      .cue {{ background:#1e293b; border-left:4px solid #10b981; padding:7px 9px; border-radius:8px; font-size:11.5px; line-height:1.38; color:#a7f3d0; }}
      .tap-hint-bar {{
        flex: 0 0 auto;
        text-align: center;
        font-size: 10px;
        font-weight: 700;
        color: #94a3b8;
        padding: 2px 8px;
        background: rgba(15, 23, 42, 0.85);
      }}
      .controls {{
        flex: 0 0 auto;
        display:flex; justify-content:space-between; align-items:center; gap:6px;
        padding:8px 12px 10px 12px; border-top:1px solid #1e293b;
        background: #0f172a;
        position: relative; z-index: 10;
      }}
      .ctrl-btn {{ background:#1e293b; color:#fff; border:1px solid #475569; border-radius:999px; padding:6px 12px; font-size:11.5px; font-weight:800; cursor:pointer; white-space:nowrap; }}
      .ctrl-btn.play {{ background:#f59e0b; color:#0f172a; border-color:#fbbf24; }}

      /* Invisible Left/Right Tap Navigation Zones (tap left -> Prev, tap right -> Next) */
      .tap-zone {{
        position: absolute;
        top: 38px;
        bottom: 62px;
        width: 40%;
        z-index: 6;
        background: transparent;
        border: none;
        padding: 0;
        margin: 0;
        cursor: pointer;
        outline: none;
        display: flex;
        align-items: center;
      }}
      .tap-left {{ left: 0; justify-content: flex-start; padding-left: 8px; }}
      .tap-right {{ right: 0; justify-content: flex-end; padding-right: 8px; }}
      .tap-flash {{
        opacity: 0;
        background: rgba(15, 23, 42, 0.72);
        color: #fde047;
        border: 1px solid rgba(253, 224, 71, 0.45);
        border-radius: 999px;
        padding: 6px 10px;
        font-size: 12px;
        font-weight: 900;
        transition: opacity 0.18s ease;
        pointer-events: none;
      }}
      .tap-zone.flashing .tap-flash {{ opacity: 1; }}
      @media (max-width: 520px) {{
        body {{ padding: 0; }}
        .studio-stage {{ max-width: 100%; border-radius: 16px; }}
        .hero-box {{ flex: 0 0 clamp(136px, 28vh, 200px); }}
        .title {{ font-size: 16.5px; }}
        .body {{ font-size: 12.2px; line-height: 1.4; }}
        .cue {{ font-size: 11px; padding: 6px 8px; }}
        .ctrl-btn {{ padding: 6px 10px; font-size: 11px; }}
      }}
    </style>
    </head>
    <body>
    <div class="studio-stage" id="studioStage">
      <button type="button" class="tap-zone tap-left" id="tapLeft" aria-label="Previous Feed" onclick="manualStep(-1, 'tapLeft')">
        <span class="tap-flash">‹ Prev</span>
      </button>
      <button type="button" class="tap-zone tap-right" id="tapRight" aria-label="Next Feed" onclick="manualStep(1, 'tapRight')">
        <span class="tap-flash">Next ›</span>
      </button>
      <div class="seg-row" id="segRow"></div>
      <div class="top-tag-bar">
        <span>🦅 YOU TO UPSC (@youtoupsc)</span>
        <span id="counterTag">1 / 1</span>
      </div>
      <div class="hero-box"><img id="sImg" src=""/><div class="hero-grad"></div></div>
      <div class="content-box">
        <div><span class="pill p-red" id="sBadge"></span><span class="pill p-gold" id="sPyq"></span></div>
        <div class="title" id="sTitle"></div>
        <div class="sub" id="sSub"></div>
        <div class="body" id="sBody"></div>
        <div class="cue" id="sHook"></div>
      </div>
      <div class="tap-hint-bar">👈 Tap Left: Previous • Tap Right: Next 👉</div>
      <div class="controls">
        <button type="button" class="ctrl-btn" onclick="manualStep(-1, 'tapLeft')">◀ Prev</button>
        <button type="button" class="ctrl-btn play" id="btnToggle" onclick="togglePlay()">⏸ Auto ({pace_sec}s)</button>
        <button type="button" class="ctrl-btn" onclick="manualStep(1, 'tapRight')">Next ▶</button>
      </div>
    </div>
    <script>
      var slides = {slides_json};
      var idx = 0;
      var playing = true;
      var timer = null;
      var paceMs = {pace_sec * 1000};

      function draw() {{
        if (!slides.length) return;
        var s = slides[idx];
        var segs = document.getElementById("segRow");
        segs.style.gridTemplateColumns = "repeat(" + slides.length + ", 1fr)";
        segs.innerHTML = slides.map(function(_, i) {{ return "<div class='seg " + (i <= idx ? "on" : "") + "'></div>"; }}).join("");
        document.getElementById("counterTag").textContent = (idx + 1) + " / " + slides.length;
        document.getElementById("sImg").src = s.img;
        document.getElementById("sBadge").textContent = s.badge;
        document.getElementById("sPyq").textContent = s.pyq;
        document.getElementById("sTitle").textContent = s.title;
        document.getElementById("sSub").textContent = s.sub;
        document.getElementById("sBody").textContent = s.body;
        document.getElementById("sHook").textContent = "🎙️ Script Hook: " + s.hook;
        var contentEl = document.querySelector(".content-box");
        if (contentEl) contentEl.scrollTop = 0;
      }}
      function step(delta) {{
        if (!slides.length) return;
        idx = (idx + delta + slides.length) % slides.length;
        draw();
      }}
      function flashZone(zoneId) {{
        var z = document.getElementById(zoneId);
        if (!z) return;
        z.classList.add("flashing");
        setTimeout(function() {{ z.classList.remove("flashing"); }}, 260);
      }}
      function manualStep(delta, zoneId) {{
        step(delta);
        if (zoneId) flashZone(zoneId);
        if (playing) startAuto();
      }}
      function startAuto() {{
        if (timer) clearInterval(timer);
        timer = setInterval(function() {{ step(1); }}, paceMs);
      }}
      function togglePlay() {{
        playing = !playing;
        var b = document.getElementById("btnToggle");
        if (playing) {{
          b.textContent = "⏸ Auto (" + ({pace_sec}) + "s)";
          b.classList.add("play");
          startAuto();
        }} else {{
          clearInterval(timer);
          b.textContent = "▶ Resume";
          b.classList.remove("play");
        }}
      }}
      document.addEventListener("keydown", function(ev) {{
        if (ev.key === "ArrowLeft") manualStep(-1, "tapLeft");
        else if (ev.key === "ArrowRight") manualStep(1, "tapRight");
      }});
      var stageEl = document.getElementById("studioStage");
      var touchStartX = null;
      if (stageEl) {{
        stageEl.addEventListener("touchstart", function(ev) {{
          if (ev.touches && ev.touches.length === 1) touchStartX = ev.touches[0].clientX;
        }}, {{ passive: true }});
        stageEl.addEventListener("touchend", function(ev) {{
          if (touchStartX === null || !ev.changedTouches || !ev.changedTouches.length) return;
          var dx = ev.changedTouches[0].clientX - touchStartX;
          touchStartX = null;
          if (dx > 45) manualStep(-1, "tapLeft");
          else if (dx < -45) manualStep(1, "tapRight");
        }}, {{ passive: true }});
      }}
      draw();
      startAuto();
    </script>
    </body>
    </html>"""
    st.markdown('<span class="shorts-frame-anchor"></span>', unsafe_allow_html=True)
    _embed_html(shorts_html, height=620)


if st.session_state["shorts_mode"]:
    _render_shorts_explainer_studio()
    st.stop()


# =========================================================================
# 4. ZEPTO-STYLE SUBJECT CARDS (Single Responsive Navigation Bar)
# =========================================================================
st.markdown('<span class="nav-tabs-anchor"></span>', unsafe_allow_html=True)
tab_cols = st.columns(len(CORE_TABS))
for idx, (tab_key, _, label, *_rest) in enumerate(CORE_TABS):
    with tab_cols[idx]:
        is_active = active_tab == tab_key
        if st.button(label, key=f"nav_tab_{idx}", type="primary" if is_active else "secondary", width="stretch"):
            st.session_state["active_nav_tab"] = tab_key
            st.session_state["active_tab"] = tab_key
            st.rerun()


# =========================================================================
# 5. REUSABLE UI COMPONENTS (Banners, HD Box, Lightbox, News Cards, MCQs)
# =========================================================================
def _render_tab_banner(theme_svg_key: str, title: str, subtitle: str, border_color: str = "#2563eb"):
    svg_markup = thematic_assets.get_tab_banner_svg(theme_svg_key, size=40)
    st.markdown(f"""
    <div class="tab-hero-strip" style="border-left-color: {border_color};">
        <div style="flex-shrink:0;line-height:0;">{svg_markup}</div>
        <div>
            <h3 class="tab-hero-title">{html.escape(title)}</h3>
            <p class="tab-hero-sub">{html.escape(subtitle)}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


def _render_hd_photo_box(img_url: str, caption: str):
    safe_img = html.escape(_resolve_browser_img_src(img_url))
    safe_cap = html.escape(caption or "")
    st.markdown(f"""
    <div class="hd-photo-frame">
        <img src="{safe_img}" alt="{safe_cap}" loading="lazy" />
        <div class="hd-photo-overlay">{safe_cap}</div>
    </div>
    """, unsafe_allow_html=True)


def _render_hd_lightbox(modal_key: str):
    modal = st.session_state.get(modal_key)
    if not modal:
        return
    st.markdown(f"""
    <div class="hd-lightbox-box">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
            <b style="font-size:1.05rem;">🔍 Full HD Portrait — {html.escape(modal.get('title', ''))}</b>
            <span style="font-size:0.78rem;color:#34d399;font-weight:700;">Wikimedia Original HD Resolution</span>
        </div>
        <img src="{html.escape(modal.get('url', ''))}" alt="{html.escape(modal.get('title', ''))}" />
        <p style="font-size:0.86rem;color:#cbd5e1;margin:8px 0 0 0;">{html.escape(modal.get('caption', ''))}</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("✖ Close Full HD Photo", key=f"close_{modal_key}", type="primary"):
        st.session_state[modal_key] = None
        st.rerun()


def _render_popup_mcq_block(mcq_obj: dict, unique_key: str, context_title: str = ""):
    st.markdown(f"""
    <div class="inline-mcq-card" style="margin:6px 0 8px 0;">
        <span class="gs-badge">⚡ QUICK PYQ / IUCN / WPA CHECK</span>
        <div style="font-weight:700;color:#0f172a;margin-top:5px;white-space:pre-line;font-size:0.9rem;">{html.escape(mcq_obj['q'])}</div>
    </div>
    """, unsafe_allow_html=True)
    pick = st.radio("Select option:", mcq_obj["options"], key=f"pmcq_rad_{unique_key}", index=None, label_visibility="collapsed")
    if st.button("✅ Check Answer", key=f"pmcq_chk_{unique_key}"):
        if pick is None:
            st.warning("Pick an option first.")
        else:
            st.session_state["mcq_answers"][f"popup_{unique_key}"] = pick
            database.record_mastered_item(f"pmcq_{unique_key}")
            st.rerun()
    sub = st.session_state["mcq_answers"].get(f"popup_{unique_key}")
    if sub is not None:
        corr = mcq_obj["options"][mcq_obj["ans"]]
        if sub == corr:
            st.success(f"🎯 **Spot On!** {mcq_obj['exp']}")
        else:
            st.error(f"❌ **Correct Answer:** `{corr}` — {mcq_obj['exp']}")


def _dedupe_display_articles(raw_list):
    seen_urls = set()
    seen_titles = set()
    unique_items = []
    for art in raw_list:
        t = (art.get("title") or "").strip()
        is_bad, _ = agent.is_low_yield_tabloid(t, art.get("short_summary") or "")
        if is_bad:
            continue
        nu = database.normalize_url(art.get("link", ""))
        nt = database.normalize_title(t)
        if nu and nu in seen_urls:
            continue
        if len(nt) >= 12 and nt in seen_titles:
            continue
        if nu:
            seen_urls.add(nu)
        if len(nt) >= 12:
            seen_titles.add(nt)
        unique_items.append(art)
    return unique_items


def _render_inline_mcq(mcq: dict, slot_key: str):
    tag_safe = html.escape(str(mcq.get("tag") or "PRELIMS MCQ"))
    q_safe = html.escape(str(mcq.get("question") or ""))
    src_title = (mcq.get("source_title") or "").strip()
    pub_date = (mcq.get("published_date") or "").strip()
    meta_html = ""
    if src_title:
        date_bit = f" · {html.escape(pub_date)}" if pub_date else ""
        meta_html = f'<div style="font-size:0.75rem;color:#0369a1;font-weight:700;margin-top:4px;">🆕 News Basis: {html.escape(src_title[:105])}{date_bit}</div>'
    st.markdown(f"""
    <div class="inline-mcq-card">
        <span class="gs-badge">⚡ INLINE PRELIMS MCQ · {tag_safe}</span>
        {meta_html}
        <div style="font-weight: 700; color: #0f172a; margin-top: 6px; white-space: pre-line; font-size: 0.94rem;">{q_safe}</div>
    </div>
    """, unsafe_allow_html=True)
    choice = st.radio(
        "Pick the accurate statement code:",
        mcq["options"],
        key=f"inline_radio_{slot_key}",
        index=None,
        label_visibility="collapsed"
    )
    if st.button("✅ Check Statement Answer", key=f"check_mcq_{slot_key}"):
        if choice is None:
            st.warning("Select one option above first.")
        else:
            st.session_state["mcq_answers"][slot_key] = choice
            database.record_mastered_item(f"mcq_{slot_key}")
            st.rerun()

    submitted = st.session_state["mcq_answers"].get(slot_key)
    if submitted is not None:
        correct_text = mcq["options"][mcq["correct_index"]]
        if submitted == correct_text:
            st.success(f"🎯 **Spot On!** {mcq['explanation']}")
        else:
            st.error(f"❌ **Trap Triggered!** Correct answer: `{correct_text}`\n\n{mcq['explanation']}")


def _render_five_slide_briefing(slides: list, heading: str, state_key: str):
    idx_key = f"slide_idx_{state_key}"
    if idx_key not in st.session_state:
        st.session_state[idx_key] = 0
    total = min(5, len(slides))
    cur_idx = st.session_state[idx_key] % total
    cur = slides[cur_idx]

    st.markdown(f"#### 📸 {heading} — 5-Slide Quick Briefing")
    segs_html = "".join(f'<div class="story-seg {"done" if i <= cur_idx else ""}"></div>' for i in range(total))
    st.markdown(f'<div class="story-progress-bars">{segs_html}</div>', unsafe_allow_html=True)

    c_img, c_txt = st.columns([1.15, 2.2])
    with c_img:
        _render_hd_photo_box(cur.get("image_url", ""), cur.get("title", ""))
    with c_txt:
        st.markdown(f"""
        <div class="story-slide-card">
            <span class="gs-badge">{cur.get('tag', f'SLIDE {cur_idx+1} / {total}')}</span>
            <span class="src-badge">{cur.get('metric', 'High Yield')}</span>
            <h3 style="margin: 8px 0 6px 0; color: #0f172a; font-size: 1.2rem;">{cur['title']}</h3>
            <p style="font-size: 0.94rem; color: #334155; line-height: 1.6; margin: 0;">{cur['highlight']}</p>
        </div>
        """, unsafe_allow_html=True)
        nav_p, nav_mid, nav_n = st.columns([1, 1.4, 1])
        with nav_p:
            if st.button("◀ Prev", key=f"prev_{state_key}", width="stretch"):
                st.session_state[idx_key] = (cur_idx - 1) % total
                st.rerun()
        with nav_mid:
            st.caption(f"Slide **{cur_idx + 1} / {total}**")
        with nav_n:
            if st.button("Next ▶", key=f"next_{state_key}", width="stretch", type="primary"):
                st.session_state[idx_key] = (cur_idx + 1) % total
                st.rerun()


def render_article_cards(article_list, show_inline_mcqs: bool = True, batch_cap: int = 12):
    unique_articles = _dedupe_display_articles(article_list or [])
    if not unique_articles:
        st.info("No articles match this filter right now. Tap **All Feed** or open the top-left menu to sync.")
        return

    show_archive = st.session_state.get("show_full_archive", False)
    visible_articles = unique_articles if show_archive else unique_articles[:batch_cap]
    fresh_mcqs = database.get_latest_daily_mcqs(limit=12)
    mcqs = fresh_mcqs + portal_content.INLINE_PRELIMS_MCQS

    for idx, art in enumerate(visible_articles, 1):
        pid = art.get("pib_id") or f"art_{idx}"
        gs_tag = art.get("gs_paper") or "GS-2"
        if gs_tag.strip().lower() == "none":
            gs_tag = "GS-2"
        source_short = _clean_source_short(art.get("source_name") or "PIB")
        rel_time = _format_relative_time(art.get("published_date", ""), art.get("created_at", ""))

        title = (art.get("title") or "").strip()
        raw_body = scraper.clean_paywall_and_whitespace(art.get("raw_content") or "")
        raw_body = re.sub(r"^(?:Updated|Published)\s*[-–:]\s*[^\n]+\n*", "", raw_body, flags=re.I | re.M).strip()
        summary = scraper.clean_paywall_and_whitespace(art.get("short_summary") or "")
        prelims = (art.get("prelims_facts") or "").strip()
        mains = (art.get("mains_pointer") or "").strip()

        for pw_pat in [
            "active subscription", "subscription benefits", "premium stories",
            "subscribed with another email", "logout and login", "today's cache",
            "top 5 technology stories", "data point", "thedge", "health matters",
            "the hindu on books", "photo credit:",
        ]:
            if pw_pat in summary.lower():
                summary = re.sub(re.escape(pw_pat) + r"[^\n]*(?:\n|$)", "", summary, flags=re.I).strip()
            if pw_pat in raw_body.lower():
                raw_body = re.sub(re.escape(pw_pat) + r"[^\n]*(?:\n|$)", "", raw_body, flags=re.I).strip()

        if len(summary) < 35 and len(raw_body) >= 35:
            body_sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", raw_body) if len(s.strip()) > 30]
            summary = " ".join(body_sents[:3])[:380].strip()
        if len(summary) < 35:
            summary = f"Official policy briefing covering {title}. Focuses on statutory mandate and institutional execution."
        if len(raw_body) < 35:
            raw_body = summary

        raw_img_val = (art.get("image_url") or "").strip()
        if media_verifier.is_junk_or_generic_url(raw_img_val) or (not raw_img_val.startswith("http") and not os.path.exists(raw_img_val)):
            img_url = media_verifier.ensure_https_image("")
        else:
            img_url = raw_img_val if (not raw_img_val.startswith("http") and os.path.exists(raw_img_val)) else media_verifier.ensure_https_image(raw_img_val)

        raw_link = (art.get("link") or "").strip()
        if ("pib.gov.in" in raw_link.lower() or pid.isdigit()) and pid.isdigit():
            safe_link = f"https://pib.gov.in/PressReleasePage.aspx?PRID={pid}&lang=1"
        elif raw_link.startswith("http"):
            safe_link = raw_link
        else:
            safe_link = f"https://www.google.com/search?q={urllib.parse.quote(title)}"

        with st.container():
            col_img, col_body = st.columns([1.0, 3.1])
            with col_img:
                try:
                    st.image(img_url, width="stretch")
                except Exception:
                    st.image(media_verifier.ensure_https_image(""), width="stretch")

            with col_body:
                st.markdown(f"""
                <div class="card-meta-row">
                    <div>
                        <span class="gs-badge">{gs_tag}</span>
                        <span class="src-badge">{source_short}</span>
                    </div>
                    <span class="rel-time">⏱ {rel_time}</span>
                </div>
                """, unsafe_allow_html=True)

                st.markdown(
                    f'<h4 style="margin:2px 0 6px 0;line-height:1.3;">'
                    f'<a href="{html.escape(safe_link)}" target="_blank" rel="noopener noreferrer" '
                    f'style="color:#0f172a;text-decoration:none;border-bottom:2px solid #93c5fd;">'
                    f'{html.escape(title)} <span style="font-size:0.82em;color:#2563eb;">↗</span></a></h4>',
                    unsafe_allow_html=True,
                )
                st.markdown(f"<p style='font-size:0.93rem; color:#334155; line-height:1.55; margin-bottom:10px;'>{html.escape(summary)}</p>", unsafe_allow_html=True)

                is_saved = pid in vault_ids
                b1, b2, b3 = st.columns(3)
                with b1:
                    if st.button("⚡ Prelims Trap", key=f"pt_{pid}_{idx}", width="stretch"):
                        if pid in st.session_state["open_traps"]:
                            st.session_state["open_traps"].remove(pid)
                        else:
                            st.session_state["open_traps"].add(pid)
                        database.record_mastered_item(pid)
                        st.rerun()
                with b2:
                    if st.button("✍️ Mains Fodder", key=f"mf_{pid}_{idx}", width="stretch"):
                        if pid in st.session_state["open_fodder"]:
                            st.session_state["open_fodder"].remove(pid)
                        else:
                            st.session_state["open_fodder"].add(pid)
                        database.record_mastered_item(pid)
                        st.rerun()
                with b3:
                    is_full_open = pid in st.session_state["open_full_news"]
                    if st.button("📖 Hide Full News" if is_full_open else "📰 Full News", key=f"fn_{pid}_{idx}", width="stretch"):
                        if is_full_open:
                            st.session_state["open_full_news"].remove(pid)
                        else:
                            st.session_state["open_full_news"].add(pid)
                        database.record_mastered_item(pid)
                        st.rerun()

                b4, b5 = st.columns(2)
                with b4:
                    sv_label = "✅ Saved in Vault" if is_saved else "🔖 Save to GS Vault"
                    if st.button(sv_label, key=f"sv_{pid}_{idx}", type="primary" if is_saved else "secondary", width="stretch"):
                        database.toggle_vault_item(pid)
                        database.record_mastered_item(pid)
                        st.rerun()
                with b5:
                    st.link_button("🔗 Read Original News ↗", safe_link, width="stretch")

                if pid in st.session_state["open_full_news"]:
                    paras_html = "<br/><br/>".join(
                        html.escape(line.strip())
                        for line in raw_body.splitlines()
                        if len(line.strip()) > 15
                    )
                    if not paras_html:
                        paras_html = html.escape(summary)
                    st.markdown(f"""
                    <div style="background:#f8fafc;border-left:4px solid #2563eb;border-radius:8px;padding:10px 14px;font-size:0.89rem;color:#1e293b;line-height:1.58;margin:6px 0;">
                        <b>📰 Full Dispatched Information:</b><br/>{paras_html}<br/><br/>
                        <a href="{html.escape(safe_link)}" target="_blank" rel="noopener noreferrer" style="font-size:0.82rem;font-weight:800;color:#1d4ed8;">🔗 Open Official Article Source ↗</a>
                    </div>
                    """, unsafe_allow_html=True)

                if pid in st.session_state["open_traps"]:
                    facts_html = "<br/>".join(_fmt_card_html(line.strip()) for line in prelims.splitlines() if line.strip())
                    st.markdown(f"""
                    <div class="trap-box">
                        <b>⚡ Prelims Trap &amp; Static Linkage:</b><br/>{facts_html}<br/>
                        <a href="{html.escape(safe_link)}" target="_blank" rel="noopener noreferrer" style="font-size:0.8rem;font-weight:700;color:#1d4ed8;">🔗 Verify Official Source ↗</a>
                    </div>
                    """, unsafe_allow_html=True)

                if pid in st.session_state["open_fodder"]:
                    st.markdown(f"""
                    <div class="fodder-box">
                        <b>✍️ Ready-to-Use Mains Fodder:</b><br/>{html.escape(mains or 'Connect institutional authority, statutory framework & latest outcome metrics in Mains GS answers.')}
                    </div>
                    """, unsafe_allow_html=True)

            st.markdown("<hr style='margin: 12px 0; border: none; border-top: 1px dashed #cbd5e1;'>", unsafe_allow_html=True)

        if show_inline_mcqs and idx % 3 == 0 and mcqs:
            mcq_item = mcqs[((idx // 3) - 1) % len(mcqs)]
            _render_inline_mcq(mcq_item, f"{active_tab}_{idx}_{mcq_item['id']}")

    ist_hour = (datetime.utcnow() + timedelta(hours=5, minutes=30)).hour
    batch_name = "8:00 PM Evening Batch" if (ist_hour >= 20 or ist_hour < 8) else "8:00 AM Morning Batch"
    st.markdown(f"""
    <div class="caught-up-card">
        <div style="font-size: 1.5rem;">🎉</div>
        <h3 style="margin: 4px 0; color: #065f46; font-size: 1.15rem;">You're All Caught Up for the {batch_name}!</h3>
        <p style="margin: 0; font-size: 0.9rem; color: #334155;">
            Today's Quota: <b>{quota_count} / {quota_target} Mastered</b> • Saved in GS Vault: <b>{len(vault_ids)}</b> • Streak: <b>🔥 {streak_days}d</b>
        </p>
    </div>
    """, unsafe_allow_html=True)

    if len(unique_articles) > batch_cap:
        if st.button("📚 Show Full Archive Dispatches" if not show_archive else "🔽 Focus Back on Top 12 Quota", width="stretch"):
            st.session_state["show_full_archive"] = not show_archive
            st.rerun()


# =========================================================================
# 6. TAB VIEW ROUTING
# =========================================================================
if active_tab == "🏛️ All Updates":
    quick_gs = st.pills(
        "Quick Syllabus Filter:",
        ["All", "GS-1", "GS-2", "GS-3", "KEA"],
        default="All",
        label_visibility="collapsed"
    )
    pct = int(min(100, round((quota_count / quota_target) * 100)))
    st.markdown(f"""
    <div class="quota-wrap">
        <div class="quota-top">
            <span>🎯 Today's High-Yield Quota: <b>{quota_count} / {quota_target} Mastered</b></span>
            <span style="color:#059669;">{pct}% Complete</span>
        </div>
        <div class="quota-track"><div class="quota-fill" style="width: {pct}%;"></div></div>
    </div>
    """, unsafe_allow_html=True)

    articles_all = database.get_recent_articles(
        limit=50,
        gs_filter=None if (quick_gs or "All") == "All" else quick_gs,
        search_query=search_term if search_term.strip() else None,
        date_filter=active_date_query,
        source_filter=active_source_query
    )
    render_article_cards(articles_all, show_inline_mcqs=True, batch_cap=12)

elif active_tab == "🏛️ Polity":
    _render_tab_banner("polity", "Indian Polity, Constitution & Governance (GS-2)", "Ashoka Emblem · Parliamentary Bills, Delimitation, Judiciary, Statutory Bodies & Census 2027", "#4338ca")
    sub_pol = st.pills("Polity Focus:", ["All Polity", "Polity & Governance", "Social Justice & Health"], default="All Polity")
    articles_pol = database.get_recent_articles(
        limit=40,
        gs_filter="GS-2",
        subject_filter=None if sub_pol == "All Polity" else sub_pol,
        search_query=search_term if search_term.strip() else None,
        date_filter=active_date_query,
        source_filter=active_source_query
    )
    articles_pol = [a for a in articles_pol if (a.get("main_pillar") or "") != "International"]
    render_article_cards(articles_pol, show_inline_mcqs=True, batch_cap=12)

elif active_tab == "🚀 Sci & Tech":
    _render_tab_banner(
        "scitech",
        "Indian Defence Arsenal, Submarines, Nuclear Reactors, ISRO & GS-3",
        "Verified real photographs & Prelims specs for Missiles (Agni/BrahMos/Pralay), Naval Warships & Submarines, Drones, Nuclear Power & ISRO Missions",
        "#0284c7",
    )

    _render_hd_lightbox("st_hd_modal")

    arsenal_pick = st.pills(
        "Explore Defence, Nuclear & Space Showcase:",
        defence_space_catalog.DEFENCE_CATEGORIES + ["📰 GS-3 Live News Only"],
        default="All Arsenal & Missions",
        key="st_arsenal_pills",
    )

    if arsenal_pick != "📰 GS-3 Live News Only":
        catalog_items = [
            it
            for it in defence_space_catalog.get_defence_space_catalog()
            if arsenal_pick in (None, "All Arsenal & Missions") or it.get("category") == arsenal_pick
        ]
        st_cols = st.columns(2)
        for i, item in enumerate(catalog_items):
            did = item["id"]
            hd_url = media_verifier.fetch_wikipedia_hd_original(item.get("wiki_title", item["name"]), item["image_url"])
            if "view_of_lok_sabha_chamber" in (hd_url or "").lower():
                hd_url = item["image_url"]
            is_saved_st = did in vault_ids
            with st_cols[i % 2]:
                with st.container():
                    _render_hd_photo_box(hd_url, f"{item['name']} · {item['category']}")
                    st.markdown(f"""
                    <div class="species-card" style="border-top-color:{item['badge_color']};">
                        <div style="font-size:0.78rem;font-weight:700;color:#475569;margin-bottom:4px;">{_fmt_card_html(item['designation'])}</div>
                        <span class="src-badge" style="background:{item['badge_color']};color:#fff;">{html.escape(item['specs_badge'])}</span>
                        <span class="pyq-badge">📜 {html.escape(item['pyq_tag'])}</span>
                        <p style="font-size:0.86rem;margin:7px 0 3px 0;color:#1e293b;"><b>⚙️ Weapon / Mission Speciality:</b> {_fmt_card_html(item['speciality'])}</p>
                        <p style="font-size:0.86rem;margin:0;color:#0f766e;"><b>🛡️ Strategic &amp; Exam Significance:</b> {_fmt_card_html(item['strategic_role'])}</p>
                    </div>
                    """, unsafe_allow_html=True)

                    da1, da2, da3 = st.columns(3)
                    with da1:
                        if st.button("🔍 View Full HD", key=f"zoom_def_{did}_{i}", width="stretch"):
                            st.session_state["st_hd_modal"] = {
                                "url": hd_url,
                                "title": item["name"],
                                "caption": f"{item['designation']} | {item['specs_badge']} | {item['pyq_tag']}",
                            }
                            st.rerun()
                    with da2:
                        if st.button("✅ Saved in Vault" if is_saved_st else "🔖 + Vault", key=f"def_vlt_{did}_{i}", type="primary" if is_saved_st else "secondary", width="stretch"):
                            database.toggle_vault_item(did, custom_card={
                                "pib_id": did,
                                "title": f"{item['name']} ({item['category']})",
                                "gs_paper": "GS-3 Defence / S&T",
                                "source_name": "Defence & Space Vault",
                                "short_summary": f"{item['speciality']} {item['strategic_role']}",
                                "prelims_facts": f"• **Specs:** {item['specs_badge']}\n• **Designation:** {item['designation']}\n• **PYQ Focus:** {item['pyq_tag']}",
                                "mains_pointer": item["strategic_role"],
                                "image_url": hd_url,
                                "link": "",
                            })
                            database.record_mastered_item(did)
                            st.rerun()
                    with da3:
                        if st.button("⚡ Quick MCQ", key=f"def_mcq_{did}_{i}", width="stretch"):
                            if did in st.session_state["open_st_mcqs"]:
                                st.session_state["open_st_mcqs"].remove(did)
                            else:
                                st.session_state["open_st_mcqs"].add(did)
                            st.rerun()

                    if did in st.session_state["open_st_mcqs"] and item.get("quick_mcq"):
                        _render_popup_mcq_block(item["quick_mcq"], f"def_{did}_{i}", item["name"])

        st.markdown("<hr style='margin: 18px 0; border: none; border-top: 2px dashed #bae6fd;'>", unsafe_allow_html=True)

    st.markdown("### 📰 Live GS-3 Science, Defence, Space & Economy Dispatches")
    sub_st = st.pills("GS-3 Focus:", ["All GS-3", "Science & Technology", "Defence & Security", "Economy & Infrastructure", "Environment & Agriculture"], default="All GS-3")
    articles_st = database.get_recent_articles(
        limit=40,
        gs_filter="GS-3",
        subject_filter=None if sub_st == "All GS-3" else sub_st,
        search_query=search_term if search_term.strip() else None,
        date_filter=active_date_query,
        source_filter=active_source_query
    )
    render_article_cards(articles_st, show_inline_mcqs=True, batch_cap=12)

elif active_tab == "🌐 International":
    _render_tab_banner("world", "World Affairs, United Nations & Global Groupings (GS-2)", "United Nations Emblem · Multilateral Summits (IORA, Quad, BRICS, UNAIDS) & Global Treaties", "#0369a1")
    sub_intl = st.pills("World Focus:", ["All International", "I. Groupings", "I. Organisations", "Mapping (Places in News)", "I. Summit"], default="All International")
    active_sub_intl = None if sub_intl == "All International" else sub_intl
    articles_intl = database.get_recent_articles(
        limit=40,
        pillar_filter="International",
        sub_topic_filter=active_sub_intl,
        search_query=search_term if search_term.strip() else None,
        date_filter=active_date_query,
        source_filter=active_source_query
    )
    render_article_cards(articles_intl, show_inline_mcqs=True, batch_cap=12)

elif active_tab == "🐾 Wildlife":
    _render_tab_banner("wildlife", "Biome Forest Habitat & HD Wildlife Conservation Atlas", "Switch biomes (Himalayan, Wetlands/Ramsar, Western Ghats, Desert) · + Vault & Quick MCQ popups", "#059669")

    # 1. Animated Forest Habitat HTML/CSS/SVG Scene (Biome Switcher, Karnataka Layer, + Vault, Quick MCQ, Auto-Slide)
    habitat_html = wildlife_habitat.render_animated_wildlife_habitat_html()
    _embed_html(habitat_html, height=530)

    # 2. HD Lightbox Modal
    _render_hd_lightbox("wildlife_hd_modal")

    # 3. Filterable High-Definition Wildlife Species Cards (+ PYQ, Karnataka Layer, + Vault & Quick MCQ)
    wf1, wf2 = st.columns([2.2, 1.3])
    with wf1:
        biome_pick = st.pills(
            "Filter Wildlife Profiles by Biome:",
            ["All Biomes", "Himalayan", "Wetlands / Ramsar", "Western Ghats", "Grasslands & Desert"],
            default="All Biomes",
            key="wild_biome_pills"
        )
    with wf2:
        ka_prot_only = st.toggle("🟡 Karnataka Protected Species Only", value=False, key="wild_ka_toggle")

    filtered_species = [
        sp for sp in portal_content.SPECIES_IN_NEWS
        if (biome_pick in (None, "All Biomes") or sp.get("biome") == biome_pick)
        and (not ka_prot_only or sp.get("is_karnataka", False))
    ]
    st.caption(f"Showing **{len(filtered_species)}** of **{len(portal_content.SPECIES_IN_NEWS)}** Verified IUCN / WPA 1972 Conservation Profiles · Live wildlife news dispatches appear below.")

    sp_cols = st.columns(2)
    for i, sp in enumerate(filtered_species):
        sid = sp["id"]
        hd_url = media_verifier.fetch_wikipedia_hd_original(sp.get("wiki_title", sp["name"]), sp["image_url"])
        is_saved_sp = sid in vault_ids
        with sp_cols[i % 2]:
            with st.container():
                _render_hd_photo_box(hd_url, f"{sp['name']} · {sp['iucn_status']}")
                st.markdown(f"""
                <div class="species-card" style="border-top-color:{sp['iucn_badge_color']};">
                    <div style="font-size:0.78rem;font-style:italic;color:#64748b;margin-bottom:4px;">{html.escape(sp['scientific_name'])} · {html.escape(sp.get('biome',''))}</div>
                    <span class="src-badge" style="background:{sp['iucn_badge_color']};color:#fff;">IUCN: {sp['iucn_status']}</span>
                    <span class="gs-badge">WPA: {sp['wpa_schedule']}</span>
                    <span class="pyq-badge">📜 {html.escape(sp.get('pyq_tag','UPSC Focus'))}</span>
                    <p style="font-size:0.86rem;margin:7px 0 3px 0;color:#1e293b;"><b>🛡️ Protected Areas:</b> {_fmt_card_html(sp.get('protected_areas', sp['karnataka_link']))}</p>
                    <p style="font-size:0.86rem;margin:0;color:#065f46;"><b>🎯 Why in News:</b> {_fmt_card_html(sp['why_in_news'])}</p>
                </div>
                """, unsafe_allow_html=True)

                act1, act2, act3 = st.columns(3)
                with act1:
                    if st.button("🔍 View Full HD Photo", key=f"zoom_sp_{sid}_{i}", width="stretch"):
                        st.session_state["wildlife_hd_modal"] = {
                            "url": hd_url,
                            "title": sp["name"],
                            "caption": f"{sp['scientific_name']} | IUCN: {sp['iucn_status']} | {sp['wpa_schedule']} | {sp.get('pyq_tag','')}"
                        }
                        st.rerun()
                with act2:
                    if st.button("✅ Saved in Vault" if is_saved_sp else "🔖 + Vault", key=f"sp_vlt_{sid}_{i}", type="primary" if is_saved_sp else "secondary", width="stretch"):
                        database.toggle_vault_item(sid, custom_card={
                            "pib_id": sid,
                            "title": f"{sp['name']} ({sp['iucn_status']} · {sp['wpa_schedule']})",
                            "gs_paper": "GS-3 / Environment",
                            "source_name": "Wildlife PYQ Vault",
                            "short_summary": f"{sp['why_in_news']} Protected Areas: {sp.get('protected_areas','')}.",
                            "prelims_facts": f"• **IUCN Status:** {sp['iucn_status']}\n• **WPA 1972 / CITES:** {sp['wpa_schedule']} | {sp['cites']}\n• **PYQ Relevance:** {sp.get('pyq_tag','')}",
                            "mains_pointer": sp["karnataka_link"],
                            "image_url": hd_url,
                            "link": ""
                        })
                        database.record_mastered_item(sid)
                        st.rerun()
                with act3:
                    if st.button("⚡ Quick MCQ", key=f"sp_mcq_{sid}_{i}", width="stretch"):
                        if sid in st.session_state["open_wildlife_mcqs"]:
                            st.session_state["open_wildlife_mcqs"].remove(sid)
                        else:
                            st.session_state["open_wildlife_mcqs"].add(sid)
                        st.rerun()

                if sid in st.session_state["open_wildlife_mcqs"] and sp.get("quick_mcq"):
                    _render_popup_mcq_block(sp["quick_mcq"], f"sp_{sid}_{i}", sp["name"])

    st.markdown("<hr style='margin: 18px 0; border: none; border-top: 2px dashed #6ee7b7;'>", unsafe_allow_html=True)
    st.markdown("### 📰 Live Wildlife, Conservation & Species Dispatches (GS-3)")
    _wild_arts_raw = database.get_recent_articles(
        limit=80,
        search_query=search_term if search_term.strip() else None,
        date_filter=active_date_query,
        source_filter=active_source_query,
    )
    _wild_kw = re.compile(
        r"\b(?:wildlife|tiger|tigers|elephant|elephants|leopard|cheetah|rhino|rhinoceros|dolphin|turtle|crocodile|crane|hornbill|vulture|sanctuary|national park|tiger reserve|biosphere|ramsar|wetland|zoo|vandalur|forest|poaching|biodiversity|conservation)\b",
        re.I,
    )
    _wild_arts = [
        a for a in _wild_arts_raw
        if _wild_kw.search(f"{a.get('title','')} {a.get('subject_group','')} {a.get('short_summary','')}")
    ]
    if _wild_arts:
        st.caption(f"Showing **{len(_wild_arts)}** live news dispatches featuring animals, tiger reserves, wetlands & conservation (newly synced articles update here automatically).")
        render_article_cards(_wild_arts, show_inline_mcqs=True, batch_cap=10)
    else:
        st.info("No recent live wildlife news dispatches match current filters. Use 'Fetch Latest News Now' in the sidebar to ingest today's feeds.")

elif active_tab == "🟡 Karnataka":
    _render_tab_banner("kea", "Karnataka (KEA / KPSC) Current Affairs, Reserves & Budget Pulse", "Vidhana Soudha Crest · 5-Slide KEA Briefing, Protected Wetlands & Latest Karnataka Dispatches", "#d97706")
    _render_five_slide_briefing(portal_content.STORY_SLIDES_KARNATAKA, "Karnataka (KEA / KPSC) High-Yield Pulse", "kea")

    with st.expander("🌳 Karnataka Protected Wetlands & Ramsar Layer (KEA PYQ Must-Knows)", expanded=False):
        kp_cols = st.columns(2)
        for idx, kp in enumerate(geography_atlas.KARNATAKA_PROTECTED_WETLANDS):
            with kp_cols[idx % 2]:
                st.markdown(f"""
                <div class="atlas-card" style="border-top-color:#16a34a;">
                    <span class="src-badge" style="background:#dcfce7;color:#166534;">{html.escape(kp['type'])}</span>
                    <span class="gs-badge">{html.escape(kp['district'])}</span>
                    <h4 style="margin:6px 0;color:#0f172a;">📍 {html.escape(kp['name'])}</h4>
                    <p style="font-size:0.86rem;color:#334155;margin:0;">{html.escape(kp['facts'])}</p>
                </div>
                """, unsafe_allow_html=True)

    st.markdown("#### 🟡 Latest Karnataka State Dispatches")
    articles_kar = database.get_recent_articles(
        limit=30,
        gs_filter="KEA",
        search_query=search_term if search_term.strip() else None,
        date_filter=active_date_query,
        source_filter=active_source_query
    )
    render_article_cards(articles_kar, show_inline_mcqs=True, batch_cap=12)

elif active_tab == "🗺️ Maps":
    _render_tab_banner("maps", "Google Maps Atlas · India & Karnataka East/West Rivers & Ramsar Explorer", "Clickable East vs West River Flowlines, Tributaries & Specialities · Karnataka Protected Layer · Ramsar Wildlife + MCQ", "#0d9488")

    map_html = interactive_map.get_interactive_map_html()
    _embed_html(map_html, height=640)

    _render_hd_lightbox("ramsar_hd_modal")

    st.markdown("#### 🌊 Rivers of India & Karnataka — East vs West Flowing & Exam Specialities")
    st.markdown("""
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px;margin-bottom:12px;">
        <div style="background:linear-gradient(135deg,#eff6ff 0%,#dbeafe 100%);border-left:4px solid #2563eb;border-radius:10px;padding:10px 12px;font-size:0.84rem;color:#1e293b;">
            <b style="color:#1e40af;">➡️ East-Flowing Rivers (Bay of Bengal)</b><br/>
            Gentle Deccan eastward tilt &bull; Longer courses carrying heavy alluvium &bull; Build fertile coastal <b>Deltas</b> (Sundarbans, Godavari, Krishna, Mahanadi, Kaveri).
        </div>
        <div style="background:linear-gradient(135deg,#ecfdf5 0%,#d1fae5 100%);border-left:4px solid #059669;border-radius:10px;padding:10px 12px;font-size:0.84rem;color:#1e293b;">
            <b style="color:#065f46;">⬅️ West-Flowing Rivers (Arabian Sea / Inland)</b><br/>
            Steep Western Ghats gradient &amp; hard-rock Rift Valleys (Narmada–Tapi) &bull; Swift short courses ideal for <b>Hydropower waterfalls</b> (Jog, Kunchikal) forming tidal <b>Estuaries</b> (plus Luni inland Rann drainage).
        </div>
    </div>
    """, unsafe_allow_html=True)

    riv_filter = st.pills(
        "Filter River Basins:",
        [
            "All Rivers (India & KA)",
            "🇮🇳 India · East-Flowing",
            "🇮🇳 India · West-Flowing",
            "🟡 Karnataka · East-Flowing",
            "🟡 Karnataka · West-Flowing",
        ],
        default="All Rivers (India & KA)",
        key="maps_river_pills",
    )

    all_rivers = geography_atlas.RIVERS_EAST_WEST_CATALOG
    if riv_filter == "🇮🇳 India · East-Flowing":
        filtered_rivers = [r for r in all_rivers if r["region"] == "India" and r["flow_direction"] == "East-Flowing"]
    elif riv_filter == "🇮🇳 India · West-Flowing":
        filtered_rivers = [r for r in all_rivers if r["region"] == "India" and r["flow_direction"] == "West-Flowing"]
    elif riv_filter == "🟡 Karnataka · East-Flowing":
        filtered_rivers = [r for r in all_rivers if r["region"] == "Karnataka" and r["flow_direction"] == "East-Flowing"]
    elif riv_filter == "🟡 Karnataka · West-Flowing":
        filtered_rivers = [r for r in all_rivers if r["region"] == "Karnataka" and r["flow_direction"] == "West-Flowing"]
    else:
        filtered_rivers = all_rivers

    riv_cols = st.columns(2)
    for r_idx, rv in enumerate(filtered_rivers):
        rid = rv["id"]
        is_west = rv["flow_direction"] == "West-Flowing"
        dir_badge = "⬅️ WEST-FLOWING" if is_west else "➡️ EAST-FLOWING"
        dir_bg = "#d1fae5" if is_west else "#dbeafe"
        dir_fg = "#065f46" if is_west else "#1e40af"
        reg_bg = "#fef3c7" if rv["region"] == "Karnataka" else "#e0e7ff"
        reg_fg = "#92400e" if rv["region"] == "Karnataka" else "#3730a3"
        spec_html = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(rv["speciality"]))
        spec_html = re.sub(r"\*(.+?)\*", r"<i>\1</i>", spec_html)
        trib_html = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(rv["tributaries"]))
        is_saved_rv = rid in vault_ids
        with riv_cols[r_idx % 2]:
            st.markdown(f"""
            <div class="atlas-card" style="border-top-color:{rv['color']};">
                <div style="display:flex;flex-wrap:wrap;gap:5px;margin-bottom:5px;">
                    <span class="src-badge" style="background:{dir_bg};color:{dir_fg};">{dir_badge}</span>
                    <span class="src-badge" style="background:{reg_bg};color:{reg_fg};">{html.escape(rv['region'].upper())}</span>
                    <span class="gs-badge">{html.escape(rv['length_km'])}</span>
                </div>
                <span class="pyq-badge">📜 {html.escape(rv['pyq_tag'])}</span>
                <h4 style="margin:6px 0 4px 0;color:#0f172a;">🌊 {html.escape(rv['name'])}</h4>
                <p style="font-size:0.84rem;color:#334155;margin:0 0 4px 0;"><b>🧭 Origin → Mouth:</b> {html.escape(rv['origin'])} ➔ {html.escape(rv['mouth'])}</p>
                <p style="font-size:0.84rem;color:#475569;margin:0 0 6px 0;"><b>🔗 Tributaries &amp; Dams:</b> {trib_html} · <i>{html.escape(rv['dams'])}</i></p>
                <div style="background:{'#ecfdf5' if is_west else '#eff6ff'};border-left:4px solid {rv['color']};padding:8px 10px;border-radius:6px;font-size:0.85rem;color:#1e293b;">
                    <b>✨ Speciality ({html.escape(rv['drainage'])}):</b><br/>{spec_html}
                </div>
            </div>
            """, unsafe_allow_html=True)

            rv_b1, rv_b2 = st.columns(2)
            with rv_b1:
                if st.button("✅ Saved in Vault" if is_saved_rv else "🔖 + Vault", key=f"rv_vlt_{rid}_{r_idx}", type="primary" if is_saved_rv else "secondary", width="stretch"):
                    database.toggle_vault_item(rid, custom_card={
                        "pib_id": rid,
                        "title": f"{rv['name']} ({rv['region']} · {rv['flow_direction']})",
                        "gs_paper": "GS-1 / Rivers",
                        "source_name": "India & KA Rivers Atlas",
                        "short_summary": rv["speciality"].replace("**", ""),
                        "prelims_facts": f"• **Origin → Mouth:** {rv['origin']} -> {rv['mouth']}\n• **Drainage:** {rv['drainage']}\n• **Tributaries:** {rv['tributaries']}",
                        "mains_pointer": f"Dams/Projects: {rv['dams']} ({rv['pyq_tag']})",
                        "image_url": (
                            "static/images/dam_linganamakki.jpg"
                            if (rv["region"] == "Karnataka" and is_west)
                            else ("static/images/dam_cauvery_krs.jpg" if rv["region"] == "Karnataka" else "static/images/dam_bhakra.jpg")
                        ),
                        "link": "",
                    })
                    database.record_mastered_item(rid)
                    st.rerun()
            with rv_b2:
                if st.button("⚡ Quick MCQ", key=f"rv_mcq_{rid}_{r_idx}", width="stretch"):
                    if rid in st.session_state["open_river_mcqs"]:
                        st.session_state["open_river_mcqs"].remove(rid)
                    else:
                        st.session_state["open_river_mcqs"].add(rid)
                    st.rerun()

            if rid in st.session_state["open_river_mcqs"] and rv.get("quick_mcq"):
                _render_popup_mcq_block(rv["quick_mcq"], f"riv_{rid}_{r_idx}", rv["name"])

    st.markdown("<hr style='margin: 18px 0; border: none; border-top: 2px dashed #cbd5e1;'>", unsafe_allow_html=True)

    st.markdown("#### 🦩 India Ramsar Wetlands & Unique Flagship Animal Explorer")
    rs_all = [
        dict(rs, hd_animal_image=media_verifier.fetch_wikipedia_hd_original(rs["animal_wiki"]))
        for rs in geography_atlas.INDIA_RAMSAR_SITES
    ]

    rs_f1, rs_f2 = st.columns([2.2, 1.3])
    with rs_f2:
        ka_ramsar_toggle = st.toggle("🟡 Highlight Karnataka Protected Areas & Wetlands", value=False, key="ramsar_ka_toggle")

    active_rs_list = [r for r in rs_all if (not ka_ramsar_toggle or r.get("is_karnataka"))] or rs_all
    with rs_f1:
        site_names = [f"{rs['name']} — {rs['animal_name']}" for rs in active_rs_list]
        selected_label = st.selectbox("Select an Indian Ramsar Site:", site_names, key="ramsar_selector")
    sel_site = active_rs_list[site_names.index(selected_label)]
    rs_uid = f"ramsar_{sel_site['id']}"
    is_saved_rs = rs_uid in vault_ids

    rc_img, rc_info = st.columns([1.2, 2.0])
    with rc_img:
        _render_hd_photo_box(sel_site["hd_animal_image"], f"{sel_site['animal_name']} · {sel_site['iucn']}")
        b_z, b_v, b_m = st.columns(3)
        with b_z:
            if st.button("🔍 Full HD", key=f"zoom_sel_{rs_uid}", width="stretch"):
                st.session_state["ramsar_hd_modal"] = {
                    "url": sel_site["hd_animal_image"],
                    "title": f"{sel_site['animal_name']} ({sel_site['name']})",
                    "caption": f"{sel_site['animal_scientific']} | IUCN: {sel_site['iucn']} | {sel_site['wpa']} | {sel_site.get('pyq_tag','')}"
                }
                st.rerun()
        with b_v:
            if st.button("✅ Saved" if is_saved_rs else "🔖 + Vault", key=f"vlt_sel_{rs_uid}", type="primary" if is_saved_rs else "secondary", width="stretch"):
                database.toggle_vault_item(rs_uid, custom_card={
                    "pib_id": rs_uid,
                    "title": f"{sel_site['name']} — {sel_site['animal_name']}",
                    "gs_paper": "GS-3 / Ramsar",
                    "source_name": "Ramsar PYQ Vault",
                    "short_summary": f"{sel_site['unique_features']} Flagship Species: {sel_site['animal_name']}.",
                    "prelims_facts": f"• **River Basin:** {sel_site['river_basin']}\n• **IUCN / WPA:** {sel_site['iucn']} | {sel_site['wpa']}\n• **PYQ Relevance:** {sel_site.get('pyq_tag','')}",
                    "mains_pointer": sel_site["animal_note"],
                    "image_url": sel_site["hd_animal_image"],
                    "link": ""
                })
                database.record_mastered_item(rs_uid)
                st.rerun()
        with b_m:
            if st.button("⚡ Quick MCQ", key=f"mcq_sel_{rs_uid}", width="stretch"):
                if rs_uid in st.session_state["open_ramsar_mcqs"]:
                    st.session_state["open_ramsar_mcqs"].remove(rs_uid)
                else:
                    st.session_state["open_ramsar_mcqs"].add(rs_uid)
                st.rerun()

    with rc_info:
        st.markdown(f"""
        <div class="atlas-card" style="border-top-color:#0d9488;">
            <span class="src-badge" style="background:#ccfbf1;color:#0f766e;">RAMSAR · {html.escape(sel_site['state'])}</span>
            <span class="gs-badge">IUCN: {html.escape(sel_site['iucn'])} · {html.escape(sel_site['wpa'])}</span>
            <span class="pyq-badge">📜 {html.escape(sel_site.get('pyq_tag','UPSC PYQ Focus'))}</span>
            <h3 style="margin:8px 0 4px 0;color:#0f172a;">🦩 {html.escape(sel_site['name'])}</h3>
            <p style="font-size:0.86rem;color:#475569;margin:0 0 8px 0;"><b>River Basin / Delta:</b> {html.escape(sel_site['river_basin'])} • <i>{html.escape(sel_site['designated'])}</i></p>
            <div style="background:#f0fdfa;border-left:4px solid #0d9488;padding:10px;border-radius:6px;font-size:0.9rem;color:#1e293b;margin-bottom:8px;">
                <b>💧 What Makes This Ramsar Site Unique:</b><br/>{_fmt_card_html(sel_site['unique_features'])}
            </div>
            <div style="background:#eff6ff;border-left:4px solid #2563eb;padding:10px;border-radius:6px;font-size:0.9rem;color:#1e293b;">
                <b>🐾 Flagship Species — {html.escape(sel_site['animal_name'])} (<i>{html.escape(sel_site['animal_scientific'])}</i>):</b><br/>
                {_fmt_card_html(sel_site['animal_note'])}
            </div>
        </div>
        """, unsafe_allow_html=True)

        if rs_uid in st.session_state["open_ramsar_mcqs"] and sel_site.get("quick_mcq"):
            _render_popup_mcq_block(sel_site["quick_mcq"], rs_uid, sel_site["name"])

    if ka_ramsar_toggle:
        st.markdown("#### 🟡 Karnataka Ramsar & Protected Wetlands Layer")
        kw_cols = st.columns(2)
        for idx, kw in enumerate(geography_atlas.KARNATAKA_PROTECTED_WETLANDS):
            with kw_cols[idx % 2]:
                st.markdown(f"""
                <div class="atlas-card" style="border-top-color:#16a34a;">
                    <span class="src-badge" style="background:#dcfce7;color:#166534;">{html.escape(kw['type'])}</span>
                    <span class="gs-badge">{html.escape(kw['district'])}</span>
                    <h4 style="margin:6px 0;color:#0f172a;">🌳 {html.escape(kw['name'])}</h4>
                    <p style="font-size:0.86rem;color:#334155;margin:0;">{html.escape(kw['facts'])}</p>
                </div>
                """, unsafe_allow_html=True)

    with st.expander(f"📋 Browse All {len(rs_all)} Indian Ramsar Flagship Animal Profiles (HD Grid)", expanded=False):
        r_cols = st.columns(2)
        for idx, rs in enumerate(rs_all):
            with r_cols[idx % 2]:
                _render_hd_photo_box(rs["hd_animal_image"], f"{rs['name']} · {rs['animal_name']}")
                st.markdown(f"""
                <div class="atlas-card" style="border-top-color:#0d9488;">
                    <span class="src-badge" style="background:#ccfbf1;color:#0f766e;">{html.escape(rs['state'])}</span>
                    <span class="gs-badge">IUCN: {html.escape(rs['iucn'])}</span>
                    <span class="pyq-badge">📜 {html.escape(rs.get('pyq_tag',''))}</span>
                    <h4 style="margin:6px 0;color:#0f172a;">{html.escape(rs['animal_name'])}</h4>
                    <p style="font-size:0.85rem;color:#334155;margin:0;">{html.escape(rs['unique_features'])}</p>
                </div>
                """, unsafe_allow_html=True)
                if st.button("🔍 View Full HD Photo", key=f"zoom_grid_rs_{idx}", width="stretch"):
                    st.session_state["ramsar_hd_modal"] = {
                        "url": rs["hd_animal_image"],
                        "title": f"{rs['animal_name']} ({rs['name']})",
                        "caption": f"{rs['animal_scientific']} | IUCN: {rs['iucn']} — {rs['animal_note']}"
                    }
                    st.rerun()

    live_geo_places = interactive_map.extract_live_places_in_news(limit=120)
    world_cnt = sum(1 for p in live_geo_places if p["scope"] == "World")
    nation_cnt = sum(1 for p in live_geo_places if p["scope"] == "Nation")
    kar_cnt = sum(1 for p in live_geo_places if p["scope"] == "Karnataka")

    with st.expander(f"📍 Live Current Affairs Places Located ({len(live_geo_places)} pins — 🌍 World: {world_cnt} | 🇮🇳 India: {nation_cnt} | 🟡 Karnataka: {kar_cnt})", expanded=False):
        place_scope = st.pills("Filter Geo Scope:", ["All Places", "World", "Nation", "Karnataka"], default="All Places")
        filtered_places = [p for p in live_geo_places if place_scope == "All Places" or p["scope"] == place_scope]
        p_cols = st.columns(2)
        for idx, p in enumerate(filtered_places):
            with p_cols[idx % 2]:
                headlines = "<br/>".join([f"• <b>{html.escape(it['title'])}</b> ({html.escape(it['source'])})" for it in p["items"][:3]])
                st.markdown(f"""
                <div class="atlas-card" style="border-top-color: {'#e11d48' if p['scope']=='World' else '#ef4444'};">
                    <span class="src-badge">{p['scope'].upper()}</span>
                    <span class="gs-badge">{len(p['items'])} Story Tag(s)</span>
                    <h4 style="margin: 6px 0; color:#0f172a;">📍 {html.escape(p['name'])}</h4>
                    <p style="font-size:0.86rem; color:#334155; margin:0; line-height:1.5;">{headlines}</p>
                </div>
                """, unsafe_allow_html=True)

elif active_tab == "🔖 GS Vault":
    _render_tab_banner("vault", f"Saved GS Revision Vault ({len(vault_ids)})", "Bookmarked News Cards, Wildlife Species & Ramsar Sites ready for rapid revision", "#4f46e5")
    vault_items = database.get_vault_articles()
    if not vault_items:
        st.info("Your GS Vault is currently empty. Tap **'🔖 Save to GS Vault'** on any card, Wildlife profile, or Ramsar wetland to build your revision deck.")
    else:
        render_article_cards(vault_items, show_inline_mcqs=False, batch_cap=50)

elif active_tab == "📚 Static Core":
    _render_tab_banner("static", "Static Core [8–10 Questions Weightage]", "Karnataka Budget · Economic Survey · Core Guarantees · Central Schemes", "#b45309")
    c1, c2 = st.columns(2)
    with c1:
        kb = portal_content.STATIC_MODULES["karnataka_budget"]
        st.markdown(f"""
        <div class="static-card">
            <span class="gs-badge">{kb['weightage']}</span>
            <h4 style="color:#0f172a;margin:8px 0;">📊 {kb['title']}</h4>
            <div style="font-size:0.92rem;line-height:1.65;color:#334155;">{"<br>".join(kb['pointers'])}</div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        kes = portal_content.STATIC_MODULES["karnataka_economic_survey"]
        st.markdown(f"""
        <div class="static-card">
            <span class="gs-badge">{kes['weightage']}</span>
            <h4 style="color:#0f172a;margin:8px 0;">📈 {kes['title']}</h4>
            <div style="font-size:0.92rem;line-height:1.65;color:#334155;">{"<br>".join(kes['pointers'])}</div>
        </div>
        """, unsafe_allow_html=True)
    c3, c4 = st.columns(2)
    with c3:
        ks = portal_content.STATIC_MODULES["karnataka_schemes"]
        st.markdown(f"""
        <div class="static-card" style="border-top-color:#10b981;">
            <span class="gs-badge">{ks['weightage']}</span>
            <h4 style="color:#0f172a;margin:8px 0;">🟡 {ks['title']}</h4>
            <div style="font-size:0.92rem;line-height:1.65;color:#334155;">{"<br>".join(ks['pointers'])}</div>
        </div>
        """, unsafe_allow_html=True)
    with c4:
        cs = portal_content.STATIC_MODULES["central_schemes"]
        st.markdown(f"""
        <div class="static-card" style="border-top-color:#3b82f6;">
            <span class="gs-badge">{cs['weightage']}</span>
            <h4 style="color:#0f172a;margin:8px 0;">🇮🇳 {cs['title']}</h4>
            <div style="font-size:0.92rem;line-height:1.65;color:#334155;">{"<br>".join(cs['pointers'])}</div>
        </div>
        """, unsafe_allow_html=True)

elif active_tab == "🧠 Static Recall":
    _render_tab_banner(
        "recall",
        "Current Affairs → Static Recall Drill",
        "Reverse-map today's breaking news headlines straight to UPSC/KEA Constitutional Articles, Acts & Core Static Theory",
        "#7e22ce",
    )
    rc_arts = database.get_recent_articles(limit=40)
    recall_cards = agent.build_ca_static_recall_cards(rc_arts)

    rc_f1, rc_f2 = st.columns([2.5, 1.3])
    with rc_f1:
        recall_cat = st.pills(
            "Filter Static Syllabus Link:",
            ["All CA Recall", "Polity & Acts", "Economy & RBI", "Sci-Tech & Defence", "Environment & Geo", "Karnataka KEA", "IR & Culture"],
            default="All CA Recall",
            key="recall_cat_pills",
        )
    with rc_f2:
        self_test_mode = st.toggle("🎯 Self-Test (Hide Answers Until Reveal)", value=True, key="recall_self_test_toggle")

    shown_recall = [
        rc for rc in recall_cards
        if recall_cat in (None, "All CA Recall") or rc.get("topic_category") == recall_cat
    ]
    st.caption(f"Showing **{len(shown_recall)}** active CA-linked Static Recall drills derived from latest live dispatches.")

    for r_i, rc in enumerate(shown_recall[:18], 1):
        rc_id = rc["id"]
        is_revealed = (not self_test_mode) or (rc_id in st.session_state["open_recall_answers"])
        is_saved_rc = (rc["pib_id"] in vault_ids) if rc["pib_id"] else (rc_id in vault_ids)
        prompts_li = "".join(f"<li style='margin-bottom:4px;'>{html.escape(q)}</li>" for q in rc["recall_prompts"])

        st.markdown(f"""
        <div class="static-card" style="border-top-color:#7e22ce;">
            <div class="card-meta-row">
                <div>
                    <span class="gs-badge" style="background:#f3e8ff;color:#6b21a8;">🧠 {html.escape(rc['topic_category'])}</span>
                    <span class="src-badge">{html.escape(_clean_source_short(rc['source_name']))} · {html.escape(rc['gs_paper'])}</span>
                </div>
                <span class="rel-time">📰 {html.escape(rc['published_date'] or 'Latest')}</span>
            </div>
            <div style="font-size:0.84rem;color:#475569;margin-bottom:4px;">
                <b>Current Affairs Trigger:</b>
                <a href="{html.escape(rc['news_link'])}" target="_blank" rel="noopener noreferrer" style="color:#1d4ed8;font-weight:700;text-decoration:none;border-bottom:1.5px solid #93c5fd;">
                    {html.escape(rc['news_title'])} ↗
                </a>
            </div>
            <h4 style="color:#4c1d95;margin:4px 0 8px 0;">📌 Static Target: {html.escape(rc['static_theme'])}</h4>
            <div style="background:#faf5ff;border-left:4px solid #9333ea;border-radius:8px;padding:9px 12px;font-size:0.89rem;color:#1e293b;">
                <b>❓ Test Yourself Before Revealing:</b>
                <ol style="margin:6px 0 0 18px;padding:0;">{prompts_li}</ol>
            </div>
        </div>
        """, unsafe_allow_html=True)

        rb1, rb2, rb3 = st.columns([1.2, 1.0, 1.0])
        with rb1:
            if self_test_mode:
                rev_lbl = "🔒 Hide Static Blueprint" if is_revealed else "👁️ Reveal Static Blueprint"
                if st.button(rev_lbl, key=f"rev_{rc_id}_{r_i}", type="primary" if not is_revealed else "secondary", width="stretch"):
                    if rc_id in st.session_state["open_recall_answers"]:
                        st.session_state["open_recall_answers"].remove(rc_id)
                    else:
                        st.session_state["open_recall_answers"].add(rc_id)
                    database.record_mastered_item(rc_id)
                    st.rerun()
            else:
                st.caption("✅ Answer Revealed")
        with rb2:
            vlt_target = rc["pib_id"] or rc_id
            if st.button("✅ In GS Vault" if is_saved_rc else "🔖 + Vault", key=f"rc_vlt_{rc_id}_{r_i}", width="stretch"):
                database.toggle_vault_item(vlt_target, custom_card={
                    "pib_id": vlt_target,
                    "title": f"{rc['static_theme']} ({rc['news_title'][:55]})",
                    "gs_paper": rc["gs_paper"],
                    "source_name": "CA Static Recall",
                    "short_summary": rc["news_summary"],
                    "prelims_facts": rc["static_blueprint"],
                    "mains_pointer": " | ".join(rc["recall_prompts"]),
                    "link": rc["news_link"],
                })
                database.record_mastered_item(vlt_target)
                st.rerun()
        with rb3:
            st.link_button("🔗 Read News ↗", rc["news_link"], width="stretch")

        if is_revealed:
            bp_html = "<br/>".join(_fmt_card_html(ln.strip()) for ln in rc["static_blueprint"].splitlines() if ln.strip())
            st.markdown(f"""
            <div class="fodder-box" style="border-left-color:#7e22ce;background:#f5f3ff;">
                <b>📚 Static Core Blueprint &amp; Prelims Traps:</b><br/>{bp_html}
            </div>
            """, unsafe_allow_html=True)

elif active_tab == "📝 Practice Quiz":
    _render_tab_banner("quiz", "Daily Fresh News & Statement MCQ Sprint (@youtoupsc)", "Dynamic statement-based MCQs generated from today's news + curated PYQ traps", "#16a34a")

    if not database.get_latest_daily_mcqs(limit=1):
        try:
            agent.ensure_fresh_daily_mcqs(limit=12, use_llm=False)
        except Exception:
            pass

    qf1, qf2 = st.columns([2.4, 1.2])
    with qf1:
        quiz_deck = st.pills(
            "Select Question Bank:",
            ["🆕 Today's Fresh News MCQs", "🎯 Combined Sprint (Fresh + Curated)", "📚 Curated Prelims Traps"],
            default="🆕 Today's Fresh News MCQs",
            key="quiz_deck_pills",
        )
    with qf2:
        if st.button("⚡ Generate Fresh News MCQs", key="gen_fresh_mcqs_btn", type="primary", width="stretch"):
            created_now = agent.ensure_fresh_daily_mcqs(limit=10, use_llm=True)
            if created_now > 0:
                st.toast(f"Generated {created_now} new statement MCQs from latest dispatches!", icon="⚡")
            else:
                st.toast("All recent dispatches already have active MCQs. Sync new feeds in Ops for more!", icon="✅")
            st.rerun()

    fresh_quiz_list = database.get_latest_daily_mcqs(limit=30)
    curated_list = portal_content.INLINE_PRELIMS_MCQS + [
        {
            "id": f"daily_{q['id']}",
            "tag": "KEA & UPSC STATIC/CA",
            "question": q["question"],
            "options": q["options"],
            "correct_index": q["correct_index"],
            "explanation": q["explanation"],
        }
        for q in portal_content.DAILY_QUIZ_QUESTIONS
    ]

    if quiz_deck == "📚 Curated Prelims Traps":
        all_mcqs = curated_list
    elif quiz_deck == "🎯 Combined Sprint (Fresh + Curated)":
        all_mcqs = fresh_quiz_list + curated_list
    else:
        all_mcqs = fresh_quiz_list if fresh_quiz_list else curated_list

    attempted_q = 0
    correct_q = 0
    for idx_chk, q_chk in enumerate(all_mcqs, 1):
        sk_chk = f"quiz_tab_{idx_chk}_{q_chk['id']}"
        picked = st.session_state["mcq_answers"].get(sk_chk)
        if picked is not None:
            attempted_q += 1
            if picked == q_chk["options"][q_chk["correct_index"]]:
                correct_q += 1
    acc_pct = int(round((correct_q / attempted_q) * 100)) if attempted_q else 0

    st.markdown(f"""
    <div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;
                background:linear-gradient(135deg,#ecfdf5 0%,#eff6ff 100%);border:1.5px solid #86efac;
                border-radius:12px;padding:10px 14px;margin-bottom:12px;">
        <span style="font-size:0.86rem;font-weight:800;color:#065f46;">
            🆕 Fresh News MCQs Ready: {len(fresh_quiz_list)} &nbsp;|&nbsp; 📚 Curated Traps: {len(curated_list)}
        </span>
        <span style="font-size:0.84rem;font-weight:800;color:#1e3a8a;">
            📊 Sprint Score: {correct_q}/{attempted_q} ({acc_pct}% Accuracy)
        </span>
    </div>
    """, unsafe_allow_html=True)

    for idx, q in enumerate(all_mcqs, 1):
        _render_inline_mcq(q, f"quiz_tab_{idx}_{q['id']}")

elif active_tab == "🛡️ Overhead Flow Path":
    _render_tab_banner("ops", "Wire Quality, Paywall Scrub & Deduplication Ops", "Zero-duplicate ingestion telemetry, GS analytics & HD media audit", "#0284c7")
    stats = database.get_dashboard_stats()
    conn_ov = database.get_connection()
    c_ov = conn_ov.cursor()
    c_ov.execute("SELECT COUNT(*), SUM(CASE WHEN telegram_sent=1 THEN 1 ELSE 0 END) FROM articles WHERE is_relevant=1")
    ov_row = c_ov.fetchone()
    conn_ov.close()

    total_rel = ov_row[0] if ov_row else 0
    tg_sent = ov_row[1] if ov_row and ov_row[1] else 0

    k1, k2, k3 = st.columns(3)
    with k1:
        st.metric("High-Yield Dispatches", f"{total_rel}")
    with k2:
        st.metric("Telegram Sent (Once)", f"{tg_sent}")
    with k3:
        st.metric("GS Vault Saved", f"{len(vault_ids)}")

    run_c1, run_c2 = st.columns(2)
    with run_c1:
        if st.button("🚀 Run Live Online Image & Exam Filter Audit", type="primary", width="stretch"):
            with st.spinner("Auditing headlines, paywall scrub, zero-yield filter & online images..."):
                audit_res = media_verifier.OverheadInspector.audit_and_repair_all(force_reverify_images=True)
                st.success(f"Audited {audit_res['total']} articles | Images: {audit_res['repaired_images']} | Titles: {audit_res['repaired_titles']}")
                st.rerun()
    with run_c2:
        if st.button("🧹 Deduplicate Wire Database", width="stretch"):
            removed = database.deduplicate_all()
            st.success(f"Removed {removed} duplicate row(s). Database clean.")
            if removed > 0:
                st.rerun()

    col_g1, col_g2 = st.columns(2)
    with col_g1:
        st.markdown("#### 🏛 GS Paper Distribution")
        gs_df = pd.DataFrame(list(stats.get("gs_papers", {}).items()), columns=["GS Paper", "Articles"])
        if not gs_df.empty:
            st.bar_chart(gs_df.set_index("GS Paper"), color="#f59e0b")
    with col_g2:
        st.markdown("#### 📁 Pillar Distribution")
        pillar_df = pd.DataFrame(list(stats.get("pillars", {}).items()), columns=["Pillar", "Articles"])
        if not pillar_df.empty:
            st.bar_chart(pillar_df.set_index("Pillar"), color="#2563eb")
