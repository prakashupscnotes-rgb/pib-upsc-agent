"""
CHRONICLE // PULSE — Editorial Neo-Brutalist meets Swiss Grid Intelligence UI
Renders the complete self-contained high-contrast web interface inside Streamlit
with zero-reload interactivity for Reading Depth, Recall Mode, Audio Briefing,
Context Thread Timelines, OLED Dark Mode, Sparklines, Heatmaps & CARTO Atlas.
"""

import json
import interactive_map


def render_chronicle_html(payload: dict, map_data: dict) -> str:
    """Generates the complete HTML/CSS/JS experience for CHRONICLE // PULSE."""
    safe_payload_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    safe_map_json = json.dumps(map_data, ensure_ascii=False).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="en" data-theme="archival">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>CHRONICLE // PULSE — Intelligence Wire</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,600;0,700;0,800;1,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
  :root {{
    --bg: #F7F5F0;
    --surface: #FFFFFF;
    --surface-alt: #EFECE4;
    --ink: #111111;
    --muted: #575652;
    --border: #111111;
    --hairline: rgba(17, 17, 17, 0.22);
    --accent: #FF3B00;
    --accent-ink: #FFFFFF;
    --invert-bg: #111111;
    --invert-ink: #F7F5F0;
    --serif: 'Instrument Serif', 'Playfair Display', Georgia, serif;
    --sans: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    --mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, monospace;
  }}

  html[data-theme="oled"] {{
    --bg: #0D0D0E;
    --surface: #141417;
    --surface-alt: #1D1D22;
    --ink: #F7F5F0;
    --muted: #A1A09A;
    --border: #32323A;
    --hairline: rgba(247, 245, 240, 0.16);
    --accent: #FF3B00;
    --accent-ink: #FFFFFF;
    --invert-bg: #F7F5F0;
    --invert-ink: #0D0D0E;
  }}

  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: var(--sans);
    transition: background-color 0.2s ease, color 0.2s ease;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
  }}

  /* Monospace Helpers */
  .mono {{ font-family: var(--mono); }}
  .serif {{ font-family: var(--serif); }}

  /* Top Utility Strip */
  .utility-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 24px;
    border-bottom: 1px solid var(--border);
    font-family: var(--mono);
    font-size: 11px;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    background: var(--bg);
    flex-wrap: wrap;
    gap: 10px;
  }}
  .live-indicator {{
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-weight: 700;
  }}
  .live-dot {{
    width: 8px; height: 8px;
    background: var(--accent);
    border-radius: 50%;
    display: inline-block;
    animation: pulse-dot 1.4s infinite;
  }}
  @keyframes pulse-dot {{
    0%, 100% {{ opacity: 1; transform: scale(1); }}
    50% {{ opacity: 0.4; transform: scale(1.35); }}
  }}
  .utility-controls {{
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }}

  /* Neo-Brutalist Buttons & Pills */
  .nb-btn {{
    font-family: var(--mono);
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    padding: 6px 12px;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--ink);
    cursor: pointer;
    transition: transform 0.12s ease, box-shadow 0.12s ease, background 0.12s ease;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    text-decoration: none;
  }}
  .nb-btn:hover {{
    transform: translate(-2px, -2px);
    box-shadow: 3px 3px 0px var(--border);
  }}
  .nb-btn.active {{
    background: var(--accent);
    color: var(--accent-ink);
    border-color: var(--accent);
  }}
  .nb-btn.dark-active {{
    background: var(--invert-bg);
    color: var(--invert-ink);
  }}
  .streak-pill {{
    font-family: var(--mono);
    font-size: 11px;
    font-weight: 700;
    padding: 6px 11px;
    border: 1px solid var(--border);
    background: var(--surface-alt);
    color: var(--ink);
  }}
  .streak-pill span {{
    color: var(--accent);
  }}

  /* Masthead */
  .masthead {{
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    align-items: center;
    padding: 20px 24px 18px 24px;
    border-bottom: 1px solid var(--border);
    gap: 16px;
  }}
  .masthead-left {{
    font-family: var(--mono);
    font-size: 11px;
    color: var(--muted);
    line-height: 1.5;
  }}
  .masthead-wordmark {{
    text-align: center;
  }}
  .wordmark-title {{
    font-family: var(--serif);
    font-size: clamp(2.4rem, 5vw, 4.4rem);
    font-weight: 400;
    letter-spacing: -0.025em;
    line-height: 0.94;
    margin: 0;
  }}
  .wordmark-slash {{
    color: var(--accent);
    font-style: italic;
    padding: 0 4px;
  }}
  .wordmark-sub {{
    font-family: var(--mono);
    font-size: 10px;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--muted);
    margin-top: 6px;
  }}
  .masthead-right {{
    text-align: right;
    font-family: var(--mono);
    font-size: 11px;
    color: var(--muted);
    line-height: 1.5;
  }}
  @media (max-width: 820px) {{
    .masthead {{ grid-template-columns: 1fr; text-align: left; }}
    .masthead-wordmark {{ text-align: left; }}
    .masthead-right {{ text-align: left; }}
  }}

  /* Swiss Grid Navigation Strip */
  .nav-strip {{
    display: flex;
    overflow-x: auto;
    border-bottom: 1px solid var(--border);
    background: var(--bg);
    scrollbar-width: none;
  }}
  .nav-strip::-webkit-scrollbar {{ display: none; }}
  .nav-tab {{
    font-family: var(--mono);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    padding: 12px 16px;
    border: none;
    border-right: 1px solid var(--hairline);
    background: transparent;
    color: var(--ink);
    cursor: pointer;
    white-space: nowrap;
    transition: background 0.12s ease;
  }}
  .nav-tab:hover {{ background: var(--surface-alt); }}
  .nav-tab.active {{
    background: var(--invert-bg);
    color: var(--invert-ink);
  }}
  .nav-tab.active .tab-num {{ color: var(--accent); }}

  /* Filter Toolbar */
  .filter-bar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    padding: 12px 24px;
    border-bottom: 1px solid var(--border);
    gap: 12px;
    background: var(--surface);
  }}
  .filter-group {{
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }}
  .search-input {{
    font-family: var(--mono);
    font-size: 12px;
    padding: 7px 12px;
    border: 1px solid var(--border);
    background: var(--bg);
    color: var(--ink);
    min-width: 240px;
    outline: none;
  }}
  .search-input:focus {{
    border-color: var(--accent);
    box-shadow: 2px 2px 0px var(--accent);
  }}
  .filter-select {{
    font-family: var(--mono);
    font-size: 11px;
    padding: 7px 10px;
    border: 1px solid var(--border);
    background: var(--bg);
    color: var(--ink);
    outline: none;
    cursor: pointer;
  }}

  /* Main Container */
  .workspace {{
    max-width: 1440px;
    margin: 0 auto;
    padding: 28px 24px 120px 24px;
  }}

  /* SIGNATURE FEATURE 1: DAILY PULSE HERO BENTO GRID */
  .bento-grid {{
    display: grid;
    grid-template-columns: repeat(12, 1fr);
    border: 1px solid var(--border);
    background: var(--surface);
    margin-bottom: 40px;
  }}
  .bento-lead {{
    grid-column: span 7;
    padding: 28px;
    border-right: 1px solid var(--border);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
  }}
  .bento-right-stack {{
    grid-column: span 5;
    display: flex;
    flex-direction: column;
  }}
  .bento-briefing {{
    padding: 22px 24px;
    border-bottom: 1px solid var(--border);
    background: var(--surface-alt);
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .bento-impact {{
    padding: 22px 24px;
    background: var(--surface);
    flex: 1;
  }}
  @media (max-width: 980px) {{
    .bento-lead {{ grid-column: span 12; border-right: none; border-bottom: 1px solid var(--border); }}
    .bento-right-stack {{ grid-column: span 12; }}
  }}

  /* Typographic Cutout Lead Story */
  .lead-meta {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 14px;
    font-family: var(--mono);
    font-size: 11px;
  }}
  .vermilion-tag {{
    background: var(--accent);
    color: #FFFFFF;
    padding: 3px 8px;
    font-family: var(--mono);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }}
  .lead-cutout-wrap {{
    position: relative;
  }}
  .lead-headline {{
    font-family: var(--serif);
    font-size: clamp(2rem, 3.6vw, 3.3rem);
    line-height: 1.02;
    letter-spacing: -0.025em;
    margin: 0 0 -18px 0;
    padding: 8px 18px 10px 0;
    background: var(--surface);
    width: 90%;
    border-right: 1px solid var(--border);
    border-bottom: 1px solid var(--border);
    color: var(--ink);
    cursor: pointer;
    position: relative;
    z-index: 3;
  }}
  @media (max-width: 760px) {{
    .lead-headline {{ width: 100%; margin: 0 0 16px 0; border-right: none; border-bottom: none; padding: 0; }}
  }}
  .lead-headline:hover {{ color: var(--accent); }}
  .lead-visual-grid {{
    display: grid;
    grid-template-columns: 1.2fr 1fr;
    gap: 20px;
    align-items: end;
    position: relative;
    z-index: 1;
  }}
  @media (max-width: 640px) {{
    .lead-visual-grid {{ grid-template-columns: 1fr; }}
  }}
  .lead-img-frame {{
    border: 1px solid var(--border);
    overflow: hidden;
    background: var(--surface-alt);
    aspect-ratio: 16 / 10;
    cursor: pointer;
  }}
  .lead-img-frame img {{
    width: 100%; height: 100%;
    object-fit: cover;
    display: block;
    transition: transform 0.35s ease;
  }}
  .lead-img-frame:hover img {{ transform: scale(1.03); }}
  .lead-deck {{
    font-size: 15px;
    line-height: 1.6;
    color: var(--ink);
    margin: 0 0 16px 0;
  }}

  /* 60-Second Briefing Ticker */
  .brief-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
    font-family: var(--mono);
    font-size: 11px;
  }}
  .brief-timer {{
    font-weight: 700;
    color: var(--accent);
    font-size: 13px;
  }}
  .brief-progress-track {{
    width: 100%; height: 3px;
    background: var(--hairline);
    margin-bottom: 14px;
    overflow: hidden;
  }}
  .brief-progress-fill {{
    height: 100%;
    background: var(--accent);
    width: 0%;
    transition: width 0.3s linear;
  }}
  .brief-story-box {{
    min-height: 92px;
    cursor: pointer;
  }}
  .brief-story-kicker {{
    font-family: var(--mono);
    font-size: 10px;
    color: var(--muted);
    text-transform: uppercase;
    margin-bottom: 6px;
  }}
  .brief-story-title {{
    font-family: var(--serif);
    font-size: 1.45rem;
    line-height: 1.15;
    margin: 0 0 8px 0;
  }}
  .brief-story-text {{
    font-size: 13px;
    line-height: 1.5;
    color: var(--muted);
    margin: 0;
  }}
  .brief-controls {{
    display: flex;
    align-items: center;
    gap: 8px;
    margin-top: 14px;
    flex-wrap: wrap;
  }}

  /* Global Impact Index */
  .impact-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 14px;
    font-family: var(--mono);
    font-size: 11px;
    font-weight: 700;
  }}
  .impact-row {{
    display: grid;
    grid-template-columns: 92px 1fr 42px;
    align-items: center;
    gap: 10px;
    margin-bottom: 10px;
    font-family: var(--mono);
    font-size: 11px;
  }}
  .impact-bar-bg {{
    height: 10px;
    border: 1px solid var(--border);
    background: var(--bg);
    position: relative;
  }}
  .impact-bar-fill {{
    height: 100%;
    background: var(--ink);
    transition: width 0.6s ease;
  }}
  .impact-row:first-of-type .impact-bar-fill {{
    background: var(--accent);
  }}

  /* Swiss Grid Article Feed */
  .section-header-rule {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    border-bottom: 2px solid var(--border);
    padding-bottom: 10px;
    margin-bottom: 24px;
  }}
  .section-title {{
    font-family: var(--serif);
    font-size: 2.2rem;
    margin: 0;
    letter-spacing: -0.02em;
  }}
  .articles-grid {{
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 24px;
  }}
  @media (max-width: 900px) {{
    .articles-grid {{ grid-template-columns: 1fr; }}
  }}

  .dispatch-card {{
    background: var(--surface);
    border: 1px solid var(--border);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: transform 0.15s ease, box-shadow 0.15s ease, border-color 0.15s ease;
  }}
  .dispatch-card:hover {{
    transform: translate(-3px, -3px);
    box-shadow: 5px 5px 0px var(--border);
  }}
  .card-top-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 16px;
    border-bottom: 1px solid var(--hairline);
    font-family: var(--mono);
    font-size: 10.5px;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.04em;
    gap: 8px;
    flex-wrap: wrap;
  }}
  .card-body-split {{
    padding: 18px 18px 14px 18px;
    display: grid;
    grid-template-columns: 190px 1fr;
    gap: 18px;
    align-items: start;
  }}
  @media (max-width: 580px) {{
    .card-body-split {{ grid-template-columns: 1fr; }}
  }}
  .card-img-box {{
    border: 1px solid var(--border);
    background: var(--surface-alt);
    aspect-ratio: 4 / 3;
    overflow: hidden;
    cursor: pointer;
    position: relative;
  }}
  .card-img-box img {{
    width: 100%; height: 100%;
    object-fit: cover;
    display: block;
  }}
  .card-gs-stamp {{
    position: absolute;
    bottom: 6px; left: 6px;
    background: var(--invert-bg);
    color: var(--invert-ink);
    font-family: var(--mono);
    font-size: 9.5px;
    font-weight: 700;
    padding: 2px 6px;
    border: 1px solid var(--border);
  }}
  .card-headline {{
    font-family: var(--serif);
    font-size: 1.55rem;
    line-height: 1.12;
    letter-spacing: -0.015em;
    margin: 0 0 10px 0;
    cursor: pointer;
    color: var(--ink);
  }}
  .card-headline:hover {{ color: var(--accent); }}
  .card-copy {{
    font-size: 13.8px;
    line-height: 1.62;
    color: var(--muted);
    margin: 0;
  }}
  .tldr-list {{
    margin: 0;
    padding-left: 16px;
    font-size: 13px;
    line-height: 1.55;
    color: var(--ink);
  }}
  .tldr-list li {{ margin-bottom: 5px; }}
  .deep-meta-box {{
    margin-top: 12px;
    padding: 10px 12px;
    background: var(--surface-alt);
    border-left: 3px solid var(--accent);
    font-size: 12.5px;
    line-height: 1.55;
  }}

  /* Card Telemetry + Sparkline/Heatmap Band */
  .card-visual-band {{
    padding: 10px 18px;
    border-top: 1px solid var(--hairline);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    background: var(--bg);
    flex-wrap: wrap;
  }}
  .telemetry-widget {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-family: var(--mono);
    font-size: 10px;
    color: var(--muted);
  }}
  .telemetry-delta {{
    color: var(--accent);
    font-weight: 700;
  }}

  /* Expandable Context Thread (30-Day Horizontal Node Timeline) */
  .thread-drawer {{
    display: none;
    padding: 14px 18px;
    border-top: 1px solid var(--border);
    background: var(--surface-alt);
  }}
  .thread-drawer.open {{ display: block; }}
  .thread-track {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    position: relative;
    padding-top: 10px;
  }}
  .thread-track::before {{
    content: "";
    position: absolute;
    top: 16px;
    left: 12px;
    right: 12px;
    height: 1px;
    background: var(--border);
    z-index: 0;
  }}
  .thread-node {{
    position: relative;
    z-index: 1;
    font-size: 11px;
  }}
  .node-dot {{
    width: 11px; height: 11px;
    border: 1px solid var(--border);
    background: var(--surface);
    margin-bottom: 6px;
  }}
  .thread-node.active .node-dot {{
    background: var(--accent);
    border-color: var(--accent);
  }}
  .node-date {{
    font-family: var(--mono);
    font-size: 9.5px;
    font-weight: 700;
    color: var(--muted);
  }}
  .thread-node.active .node-date {{ color: var(--accent); }}
  .node-label {{
    font-size: 11px;
    line-height: 1.35;
    color: var(--ink);
    margin-top: 2px;
  }}
  @media (max-width: 600px) {{
    .thread-track {{ grid-template-columns: 1fr; }}
    .thread-track::before {{ display: none; }}
  }}

  .card-actions {{
    padding: 10px 18px;
    border-top: 1px solid var(--hairline);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
  }}

  /* Sticky Floating Bottom Reading Depth Slider */
  .depth-dock {{
    position: fixed;
    bottom: 18px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 900;
    background: var(--invert-bg);
    color: var(--invert-ink);
    border: 1px solid var(--border);
    box-shadow: 4px 4px 0px var(--accent);
    padding: 6px 8px;
    display: flex;
    align-items: center;
    gap: 6px;
    font-family: var(--mono);
    font-size: 11px;
    max-width: 96vw;
    overflow-x: auto;
  }}
  .depth-label {{
    padding: 0 8px;
    opacity: 0.72;
    font-size: 10px;
    letter-spacing: 0.08em;
    white-space: nowrap;
  }}
  .depth-seg {{
    background: transparent;
    color: var(--invert-ink);
    border: 1px solid transparent;
    padding: 6px 11px;
    font-family: var(--mono);
    font-size: 10.5px;
    font-weight: 600;
    cursor: pointer;
    white-space: nowrap;
    text-transform: uppercase;
  }}
  .depth-seg.active {{
    background: var(--accent);
    color: #FFFFFF;
  }}

  /* Distraction-Free Magazine Reading Drawer */
  .drawer-backdrop {{
    position: fixed;
    inset: 0;
    background: rgba(13, 13, 14, 0.72);
    z-index: 1200;
    display: none;
    justify-content: flex-end;
  }}
  .drawer-backdrop.open {{ display: flex; }}
  .reading-drawer {{
    width: min(760px, 100vw);
    height: 100%;
    background: var(--bg);
    color: var(--ink);
    border-left: 2px solid var(--border);
    display: flex;
    flex-direction: column;
    position: relative;
  }}
  .drawer-progress-track {{
    width: 100%; height: 4px;
    background: var(--surface-alt);
    flex-shrink: 0;
  }}
  .drawer-progress-fill {{
    height: 100%;
    width: 0%;
    background: var(--accent);
  }}
  .drawer-topbar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 24px;
    border-bottom: 1px solid var(--border);
    background: var(--surface);
    font-family: var(--mono);
    font-size: 11px;
    flex-shrink: 0;
  }}
  .drawer-scroll {{
    padding: 28px 32px 72px 32px;
    overflow-y: auto;
    flex: 1;
  }}
  .drawer-title {{
    font-family: var(--serif);
    font-size: clamp(2rem, 4vw, 2.9rem);
    line-height: 1.06;
    margin: 12px 0 18px 0;
    letter-spacing: -0.02em;
  }}
  .drawer-hero-img {{
    width: 100%;
    max-height: 380px;
    object-fit: cover;
    border: 1px solid var(--border);
    margin-bottom: 22px;
  }}
  .drawer-dropcap::first-letter {{
    font-family: var(--serif);
    font-size: 3.4rem;
    float: left;
    line-height: 0.84;
    padding-right: 10px;
    color: var(--accent);
  }}
  .drawer-body {{
    font-size: 16px;
    line-height: 1.78;
    color: var(--ink);
  }}

  /* RECALL MODE: Blurred Active Recall Tokens */
  .recall-token {{
    display: inline-block;
    padding: 0 4px;
    border-bottom: 1px dashed var(--accent);
    background: var(--surface-alt);
    cursor: pointer;
    transition: filter 0.16s ease, background 0.16s ease;
    border-radius: 2px;
  }}
  body.recall-on .recall-token[data-state="blurred"] {{
    filter: blur(5.5px);
    user-select: none;
    background: var(--border);
    color: transparent;
    text-shadow: 0 0 8px var(--ink);
  }}
  body.recall-on .recall-token[data-state="blurred"]:hover {{
    filter: blur(3px);
  }}
  .recall-token[data-state="revealed"] {{
    filter: none;
    background: rgba(255, 59, 0, 0.12);
    color: var(--accent);
    font-weight: 700;
  }}
  .recall-grade-inline {{
    display: inline-flex;
    gap: 4px;
    margin-left: 5px;
    vertical-align: middle;
  }}
  .recall-mini-btn {{
    font-family: var(--mono);
    font-size: 9px;
    padding: 1px 5px;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--ink);
    cursor: pointer;
  }}
  .recall-mini-btn.ok:hover {{ background: #16a34a; color: #fff; }}
  .recall-mini-btn.miss:hover {{ background: var(--accent); color: #fff; }}

  /* Specialized Vault, Wildlife, Quiz, Atlas Containers */
  .swiss-grid-2 {{
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 20px;
  }}
  .swiss-grid-3 {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 18px;
  }}
  @media (max-width: 900px) {{
    .swiss-grid-2, .swiss-grid-3 {{ grid-template-columns: 1fr; }}
  }}
  .swiss-box {{
    background: var(--surface);
    border: 1px solid var(--border);
    padding: 22px;
  }}
  #chronicle-leaflet-map {{
    height: 620px;
    width: 100%;
    border: 1px solid var(--border);
  }}
</style>
</head>
<body>

<script id="chronicle-payload" type="application/json">{safe_payload_json}</script>
<script id="chronicle-map-data" type="application/json">{safe_map_json}</script>

<!-- TOP UTILITY STRIP -->
<div class="utility-bar">
  <div class="live-indicator">
    <span class="live-dot"></span>
    <span>LIVE INTELLIGENCE WIRE · EDITION KEA &amp; UPSC</span>
    <span id="wire-count" style="color:var(--muted); margin-left:8px;"></span>
  </div>
  <div class="utility-controls">
    <button class="nb-btn" id="btn-recall" onclick="toggleRecallMode()">
      ◉ RECALL MODE: <span id="recall-label">OFF</span>
    </button>
    <div class="streak-pill" id="streak-pill" title="Active Recall Streak">
      STREAK <span id="streak-count">00</span> 🔥 · BEST <span id="best-streak">00</span>
    </div>
    <button class="nb-btn" id="btn-theme" onclick="toggleTheme()">
      🌑 OLED MODE
    </button>
  </div>
</div>

<!-- SWISS EDITORIAL MASTHEAD -->
<header class="masthead">
  <div class="masthead-left">
    <div>EDITION // <strong id="edition-date"></strong></div>
    <div>CURATED BY <strong>@YOUTOUPSC</strong></div>
  </div>
  <div class="masthead-wordmark">
    <h1 class="wordmark-title">CHRONICLE<span class="wordmark-slash">//</span>PULSE</h1>
    <div class="wordmark-sub">FROM ASPIRATION TO ACTION · AUTONOMOUS POLICY &amp; EXAM TELEMETRY</div>
  </div>
  <div class="masthead-right">
    <div>VERIFIED SOURCES · <strong>100% ENGLISH</strong></div>
    <div>DEDUP LOCK · <strong style="color:var(--accent);">ZERO REPEATS</strong></div>
  </div>
</header>

<!-- SWISS NAVIGATION TABS -->
<nav class="nav-strip" id="nav-tabs">
  <button class="nav-tab active" data-tab="pulse" onclick="switchTab('pulse')"><span class="tab-num">01</span> DAILY PULSE</button>
  <button class="nav-tab" data-tab="national" onclick="switchTab('national')"><span class="tab-num">02</span> NATIONAL WIRE</button>
  <button class="nav-tab" data-tab="international" onclick="switchTab('international')"><span class="tab-num">03</span> GLOBAL DESK</button>
  <button class="nav-tab" data-tab="karnataka" onclick="switchTab('karnataka')"><span class="tab-num">04</span> KARNATAKA KEA</button>
  <button class="nav-tab" data-tab="static" onclick="switchTab('static')"><span class="tab-num">05</span> STATIC VAULT</button>
  <button class="nav-tab" data-tab="wildlife" onclick="switchTab('wildlife')"><span class="tab-num">06</span> WILDLIFE FIELD</button>
  <button class="nav-tab" data-tab="atlas" onclick="switchTab('atlas')"><span class="tab-num">07</span> CARTO ATLAS</button>
  <button class="nav-tab" data-tab="quiz" onclick="switchTab('quiz')"><span class="tab-num">08</span> PRACTICE DRILL</button>
  <button class="nav-tab" data-tab="ops" onclick="switchTab('ops')"><span class="tab-num">09</span> WIRE TELEMETRY</button>
</nav>

<!-- FILTER BAR -->
<div class="filter-bar" id="filter-bar">
  <div class="filter-group">
    <input type="text" id="search-box" class="search-input" placeholder="SEARCH KEYWORDS, ARTICLES, SCHEMES..." oninput="applyFilters()" />
    <select id="source-filter" class="filter-select" onchange="applyFilters()">
      <option value="ALL">SOURCE // ALL</option>
      <option value="PIB">PIB (OFFICIAL)</option>
      <option value="PM India">PM INDIA</option>
      <option value="Mann Ki Baat">MANN KI BAAT</option>
      <option value="Karnataka">KARNATAKA STATE</option>
      <option value="The Hindu">THE HINDU</option>
      <option value="Indian Express">INDIAN EXPRESS</option>
    </select>
  </div>
  <div class="filter-group" id="gs-pills">
    <button class="nb-btn active" onclick="setGsFilter('ALL', this)">ALL GS</button>
    <button class="nb-btn" onclick="setGsFilter('GS-1', this)">GS-1</button>
    <button class="nb-btn" onclick="setGsFilter('GS-2', this)">GS-2</button>
    <button class="nb-btn" onclick="setGsFilter('GS-3', this)">GS-3</button>
    <button class="nb-btn" onclick="setGsFilter('Prelims Pointer', this)">PRELIMS</button>
  </div>
</div>

<!-- MAIN WORKSPACE -->
<main class="workspace" id="main-workspace"></main>

<!-- STICKY BOTTOM READING DEPTH SLIDER -->
<div class="depth-dock" id="depth-dock">
  <span class="depth-label">READING DEPTH //</span>
  <button class="depth-seg" data-depth="tldr" onclick="setReadingDepth('tldr')">TL;DR BULLETS</button>
  <button class="depth-seg active" data-depth="standard" onclick="setReadingDepth('standard')">STANDARD READ</button>
  <button class="depth-seg" data-depth="deep" onclick="setReadingDepth('deep')">DEEP DIVE + SOURCES</button>
  <button class="depth-seg" style="border-left:1px solid rgba(255,255,255,0.22);" onclick="window.scrollTo({{top:0, behavior:'smooth'}})">TOP ↑</button>
</div>

<!-- DISTRACTION-FREE MAGAZINE READING DRAWER -->
<div class="drawer-backdrop" id="reading-drawer-wrap" onclick="if(event.target===this) closeDrawer()">
  <aside class="reading-drawer">
    <div class="drawer-progress-track"><div class="drawer-progress-fill" id="drawer-progress"></div></div>
    <div class="drawer-topbar">
      <div>
        <span id="drawer-kicker" style="color:var(--accent); font-weight:700;">DISPATCH</span>
        <span id="drawer-meta" style="color:var(--muted); margin-left:8px;"></span>
      </div>
      <div style="display:flex; gap:8px;">
        <button class="nb-btn" onclick="stepDrawer(-1)">← PREV</button>
        <button class="nb-btn" onclick="stepDrawer(1)">NEXT →</button>
        <button class="nb-btn active" onclick="closeDrawer()">✕ ESC</button>
      </div>
    </div>
    <div class="drawer-scroll" id="drawer-scroll" onscroll="updateDrawerScrollProgress()">
      <div id="drawer-content"></div>
    </div>
  </aside>
</div>

<script>
const PAYLOAD = JSON.parse(document.getElementById('chronicle-payload').textContent);
const MAP_DATA = JSON.parse(document.getElementById('chronicle-map-data').textContent);
const FALLBACK_IMG = "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/db/View_of_Lok_Sabha_chamber_in_the_New_Parliament_building%2C_New_Delhi.jpg/960px-View_of_Lok_Sabha_chamber_in_the_New_Parliament_building%2C_New_Delhi.jpg";

let state = {{
  tab: 'pulse',
  depth: 'standard',
  gs: 'ALL',
  source: 'ALL',
  search: '',
  recallMode: false,
  streak: parseInt(localStorage.getItem('cp_streak') || '0', 10),
  bestStreak: parseInt(localStorage.getItem('cp_best') || '0', 10),
  drawerIdx: null,
  briefIdx: 0,
  briefPlaying: false,
  briefSeconds: 60,
  briefRate: 1.0,
  briefTimer: null,
  filteredArticles: PAYLOAD.articles.slice(),
  leafletInstance: null,
  quizAnswers: {{}}
}};

document.getElementById('edition-date').textContent = new Date().toLocaleDateString('en-IN', {{
  weekday: 'short', year: 'numeric', month: 'short', day: '2-digit'
}}).toUpperCase();
document.getElementById('wire-count').textContent = `[ ${{PAYLOAD.articles.length}} DISPATCHES ]`;
syncStreakUI();

function esc(s) {{
  return String(s || '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}}

/* =========================================================
   ACTIVE RECALL TOKENIZER (Years, Values, Articles, Schemes)
   ========================================================= */
function annotateRecallTokens(rawText) {{
  let safe = esc(rawText);
  if (!state.recallMode) return safe;

  const pattern = /(Article\\s+\\d+[A-Z\\-]*|(?:₹|Rs\\.?|\\$)\\s?[\\d,.]+(?:\\s?(?:Lakh|Crore|Billion|Million))?|\\b\\d{1,3}(?:\\.\\d+)?%|\\b(?:19|20)\\d{2}\\b|\\b(?:NHRC|IORA|SVAMITVA|NAVYA\\s*2\\.0|KKRDB|DRDO|ISRO|CBIC|NFRA|PM-KISAN|WDC-PMKSY|NIMHANS|AIIMS|UIDAI|SEBI|BRICS|ASEAN|BIMSTEC|Project\\s+17A|INS\\s+Vindhyagiri|INS\\s+Vikrant|Shakti\\s+Scheme|Gruha\\s+Lakshmi|Gruha\\s+Jyothi|Anna\\s+Bhagya|Yuva\\s+Nidhi)\\b)/gi;
  return safe.replace(pattern, function(match) {{
    return `<span class="recall-token" data-state="blurred" onclick="revealRecallToken(event, this)">${{match}}</span>`;
  }});
}}

function revealRecallToken(ev, el) {{
  ev.stopPropagation();
  if (el.getAttribute('data-state') === 'revealed') return;
  el.setAttribute('data-state', 'revealed');
  if (el.nextElementSibling && el.nextElementSibling.classList.contains('recall-grade-inline')) return;

  const gradeSpan = document.createElement('span');
  gradeSpan.className = 'recall-grade-inline';
  gradeSpan.innerHTML = `<button class="recall-mini-btn ok" onclick="scoreRecall(event, true, this)">✓</button><button class="recall-mini-btn miss" onclick="scoreRecall(event, false, this)">✗</button>`;
  el.after(gradeSpan);
}}

function scoreRecall(ev, known, btn) {{
  ev.stopPropagation();
  const wrap = btn.parentElement;
  if (known) {{
    state.streak += 1;
    if (state.streak > state.bestStreak) state.bestStreak = state.streak;
    wrap.innerHTML = `<span style="font-family:var(--mono);font-size:9px;color:#16a34a;font-weight:700;">+1</span>`;
  }} else {{
    state.streak = 0;
    wrap.innerHTML = `<span style="font-family:var(--mono);font-size:9px;color:var(--accent);font-weight:700;">RESET</span>`;
  }}
  localStorage.setItem('cp_streak', String(state.streak));
  localStorage.setItem('cp_best', String(state.bestStreak));
  syncStreakUI();
}}

function syncStreakUI() {{
  document.getElementById('streak-count').textContent = String(state.streak).padStart(2, '0');
  document.getElementById('best-streak').textContent = String(state.bestStreak).padStart(2, '0');
}}

function toggleRecallMode() {{
  state.recallMode = !state.recallMode;
  document.body.classList.toggle('recall-on', state.recallMode);
  const btn = document.getElementById('btn-recall');
  btn.classList.toggle('active', state.recallMode);
  document.getElementById('recall-label').textContent = state.recallMode ? 'ON' : 'OFF';
  renderCurrentView();
  if (state.drawerIdx !== null) openDrawerByIndex(state.drawerIdx, false);
}}

function toggleTheme() {{
  const html = document.documentElement;
  const isOled = html.getAttribute('data-theme') === 'oled';
  html.setAttribute('data-theme', isOled ? 'archival' : 'oled');
  const btn = document.getElementById('btn-theme');
  btn.textContent = isOled ? '🌑 OLED MODE' : '☀️ ARCHIVAL PAPER';
  btn.classList.toggle('dark-active', !isOled);
  localStorage.setItem('cp_theme', isOled ? 'archival' : 'oled');
}}

if (localStorage.getItem('cp_theme') === 'oled') {{
  toggleTheme();
}}

/* =========================================================
   INLINE DATA VISUALS (SVG Sparklines & Geo Micro-Heatmaps)
   ========================================================= */
function renderVisualTelemetrySVG(vm) {{
  if (!vm) return '';
  if (vm.type === 'sparkline') {{
    const pts = vm.points || [30, 42, 38, 55, 62, 74];
    const min = Math.min(...pts) - 5;
    const max = Math.max(...pts) + 5;
    const w = 110, h = 28;
    const coords = pts.map((v, i) => {{
      const x = Math.round((i / (pts.length - 1)) * (w - 8) + 4);
      const y = Math.round(h - ((v - min) / (max - min)) * (h - 8) - 4);
      return `${{x}},${{y}}`;
    }});
    const lastPt = coords[coords.length - 1].split(',');
    return `
      <div class="telemetry-widget">
        <svg width="110" height="28" viewBox="0 0 110 28" aria-label="Sparkline">
          <polyline fill="none" stroke="var(--ink)" stroke-width="1.5" points="${{coords.join(' ')}}" />
          <circle cx="${{lastPt[0]}}" cy="${{lastPt[1]}}" r="3.2" fill="var(--accent)" />
        </svg>
        <div>
          <div style="font-weight:700; color:var(--ink);">${{esc(vm.label)}}</div>
          <div class="telemetry-delta">${{esc(vm.delta || '')}}</div>
        </div>
      </div>`;
  }}

  // Geographic Coordinate Micro-Heatmap SVG
  let px = 42, py = 14;
  if (vm.scope === 'india') {{
    px = Math.max(8, Math.min(82, Math.round(((vm.lon - 68) / 29) * 74 + 8)));
    py = Math.max(4, Math.min(24, Math.round((1 - (vm.lat - 7) / 29) * 20 + 4)));
  }} else {{
    px = Math.max(8, Math.min(82, Math.round(((vm.lon + 180) / 360) * 74 + 8)));
    py = Math.max(4, Math.min(24, Math.round((1 - (vm.lat + 60) / 140) * 20 + 4)));
  }}
  return `
    <div class="telemetry-widget" style="cursor:pointer;" onclick="event.stopPropagation(); switchTab('atlas');" title="Open CARTO Interactive Atlas">
      <svg width="90" height="28" viewBox="0 0 90 28">
        <rect x="0.5" y="0.5" width="89" height="27" fill="var(--surface-alt)" stroke="var(--hairline)" />
        <line x1="30" y1="0" x2="30" y2="28" stroke="var(--hairline)" stroke-dasharray="2,2" />
        <line x1="60" y1="0" x2="60" y2="28" stroke="var(--hairline)" stroke-dasharray="2,2" />
        <line x1="0" y1="14" x2="90" y2="14" stroke="var(--hairline)" stroke-dasharray="2,2" />
        <circle cx="${{px}}" cy="${{py}}" r="8" fill="rgba(255,59,0,0.22)" />
        <circle cx="${{px}}" cy="${{py}}" r="3" fill="var(--accent)" />
      </svg>
      <div>
        <div style="font-weight:700; color:var(--ink);">${{esc(vm.label)}}</div>
        <div style="color:var(--muted);">LAT ${{vm.lat}} · LON ${{vm.lon}}</div>
      </div>
    </div>`;
}}

/* =========================================================
   60-SECOND INTERACTIVE AUDIO / TEXT BRIEFING TICKER
   ========================================================= */
function updateBriefingDisplay() {{
  const topBriefs = PAYLOAD.articles.slice(0, 6);
  if (!topBriefs.length) return;
  const item = topBriefs[state.briefIdx % topBriefs.length];
  const kickerEl = document.getElementById('brief-kicker');
  const titleEl = document.getElementById('brief-title');
  const textEl = document.getElementById('brief-text');
  const timerEl = document.getElementById('brief-timer');
  const progEl = document.getElementById('brief-progress');
  const boxEl = document.getElementById('brief-box');
  if (!kickerEl) return;

  kickerEl.textContent = `DISPATCH 0${{(state.briefIdx % topBriefs.length) + 1}}/0${{topBriefs.length}} · ${{item.source_name.toUpperCase()}} · ${{item.gs_paper}}`;
  titleEl.innerHTML = annotateRecallTokens(item.title);
  textEl.innerHTML = annotateRecallTokens(item.tldr_bullets[0] || item.summary);
  timerEl.textContent = `00:${{String(state.briefSeconds).padStart(2, '0')}}`;
  progEl.style.width = `${{Math.round(((60 - state.briefSeconds) / 60) * 100)}}%`;
  boxEl.onclick = () => openDrawerByPibId(item.pib_id);
}}

function speakBriefText(text) {{
  if (!('speechSynthesis' in window)) return;
  try {{
    window.speechSynthesis.cancel();
    const utt = new SpeechSynthesisUtterance(text);
    utt.rate = state.briefRate;
    utt.lang = 'en-IN';
    window.speechSynthesis.speak(utt);
  }} catch (e) {{}}
}}

function toggleAudioBrief() {{
  state.briefPlaying = !state.briefPlaying;
  const btn = document.getElementById('btn-brief-play');
  if (btn) btn.innerHTML = state.briefPlaying ? '⏸ PAUSE' : '▶ PLAY 60S BRIEF';

  if (state.briefPlaying) {{
    const topBriefs = PAYLOAD.articles.slice(0, 6);
    const cur = topBriefs[state.briefIdx % topBriefs.length];
    if (cur) speakBriefText(`${{cur.title}}. ${{cur.tldr_bullets[0] || ''}}`);
    if (state.briefTimer) clearInterval(state.briefTimer);
    state.briefTimer = setInterval(() => {{
      state.briefSeconds -= 1;
      if (state.briefSeconds <= 0) {{
        state.briefSeconds = 60;
        nextBrief(true);
      }} else if (state.briefSeconds % 10 === 0) {{
        nextBrief(true);
      }} else {{
        updateBriefingDisplay();
      }}
    }}, 1000);
  }} else {{
    if (state.briefTimer) clearInterval(state.briefTimer);
    if ('speechSynthesis' in window) window.speechSynthesis.cancel();
  }}
}}

function nextBrief(autoVoice) {{
  const topBriefs = PAYLOAD.articles.slice(0, 6);
  if (!topBriefs.length) return;
  state.briefIdx = (state.briefIdx + 1) % topBriefs.length;
  updateBriefingDisplay();
  if (state.briefPlaying || autoVoice) {{
    const cur = topBriefs[state.briefIdx];
    speakBriefText(`${{cur.title}}. ${{cur.tldr_bullets[0] || ''}}`);
  }}
}}

function cycleBriefSpeed() {{
  const speeds = [1.0, 1.25, 1.5];
  state.briefRate = speeds[(speeds.indexOf(state.briefRate) + 1) % speeds.length];
  const btn = document.getElementById('btn-brief-speed');
  if (btn) btn.textContent = `${{state.briefRate}}X`;
}}

/* =========================================================
   READING DEPTH & NAVIGATION & FILTERING (ZERO RELOAD)
   ========================================================= */
function setReadingDepth(depth) {{
  state.depth = depth;
  document.querySelectorAll('.depth-seg').forEach(b => {{
    b.classList.toggle('active', b.getAttribute('data-depth') === depth);
  }});
  renderCurrentView();
  if (state.drawerIdx !== null) openDrawerByIndex(state.drawerIdx, false);
}}

function switchTab(tabName) {{
  state.tab = tabName;
  document.querySelectorAll('.nav-tab').forEach(t => {{
    t.classList.toggle('active', t.getAttribute('data-tab') === tabName);
  }});
  const showFilters = ['pulse', 'national', 'international', 'karnataka'].includes(tabName);
  document.getElementById('filter-bar').style.display = showFilters ? 'flex' : 'none';
  document.getElementById('depth-dock').style.display = showFilters ? 'flex' : 'none';
  applyFilters();
}}

function setGsFilter(gs, btn) {{
  state.gs = gs;
  document.querySelectorAll('#gs-pills .nb-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  applyFilters();
}}

function applyFilters() {{
  state.search = (document.getElementById('search-box')?.value || '').trim().toLowerCase();
  state.source = document.getElementById('source-filter')?.value || 'ALL';

  state.filteredArticles = PAYLOAD.articles.filter(art => {{
    if (state.tab === 'national' && art.pillar.toLowerCase() !== 'national') return false;
    if (state.tab === 'international' && art.pillar.toLowerCase() !== 'international') return false;
    if (state.tab === 'karnataka' && art.pillar.toLowerCase() !== 'karnataka' && !art.source_name.toLowerCase().includes('karnataka')) return false;
    if (state.gs !== 'ALL' && art.gs_paper !== state.gs) return false;
    if (state.source !== 'ALL' && !art.source_name.toLowerCase().includes(state.source.toLowerCase())) return false;
    if (state.search) {{
      const hay = `${{art.title}} ${{art.summary}} ${{art.ministry}} ${{art.sub_topic}}`.toLowerCase();
      if (!hay.includes(state.search)) return false;
    }}
    return true;
  }});

  renderCurrentView();
}}

/* =========================================================
   ARTICLE CARD RENDERER + 30D CONTEXT THREADS
   ========================================================= */
function renderCardDepthBody(art) {{
  if (state.depth === 'tldr') {{
    const items = (art.tldr_bullets || []).map(b => `<li>${{annotateRecallTokens(b)}}</li>`).join('');
    return `<ul class="tldr-list">${{items}}</ul>`;
  }}
  if (state.depth === 'deep') {{
    const rawExcerpt = esc((art.deep_dive || art.summary).slice(0, 520));
    return `
      <p class="card-copy">${{annotateRecallTokens(art.summary)}}</p>
      <div class="deep-meta-box">
        <div class="mono" style="font-size:10px; font-weight:700; margin-bottom:4px;">PRIMARY DOSSIER EXCERPT //</div>
        <div>${{annotateRecallTokens(rawExcerpt)}}${{art.deep_dive.length > 520 ? '...' : ''}}</div>
        <div style="margin-top:8px;"><strong>PRELIMS:</strong> ${{annotateRecallTokens(art.prelims_facts)}}</div>
        <div style="margin-top:4px;"><strong>MAINS THESIS:</strong> ${{annotateRecallTokens(art.mains_pointer)}}</div>
      </div>`;
  }}
  return `<p class="card-copy">${{annotateRecallTokens(art.summary)}}</p>`;
}}

function renderThreadNodes(nodes) {{
  return nodes.map(n => `
    <div class="thread-node ${{n.active ? 'active' : ''}}" ${{n.id ? `style="cursor:pointer;" onclick="openDrawerByPibId('${{esc(n.id)}}')"` : ''}}>
      <div class="node-dot"></div>
      <div class="node-date">${{esc(n.date)}}</div>
      <div class="node-label">${{esc(n.label)}}</div>
    </div>
  `).join('');
}}

function toggleContextThread(btn, cardId) {{
  const el = document.getElementById(`thread-${{cardId}}`);
  if (!el) return;
  const open = el.classList.toggle('open');
  btn.textContent = open ? 'CONTEXT THREAD · 30D [▲]' : 'CONTEXT THREAD · 30D [▼]';
  btn.classList.toggle('active', open);
}}

function renderDispatchCard(art, arrayPos) {{
  const cardKey = esc(art.pib_id);
  const idxNum = String(arrayPos + 1).padStart(2, '0');
  return `
    <article class="dispatch-card">
      <div>
        <div class="card-top-bar">
          <span><strong>#${{idxNum}}</strong> · ${{esc(art.source_name)}} · ${{esc(art.published_date)}}</span>
          <span>${{esc(art.read_time)}} · ${{esc(art.sub_topic)}}</span>
        </div>
        <div class="card-body-split">
          <div class="card-img-box" onclick="openDrawerByPibId('${{cardKey}}')">
            <img src="${{esc(art.image_url)}}" alt="${{esc(art.title)}}" loading="lazy" onerror="this.onerror=null;this.src='${{FALLBACK_IMG}}';" />
            <span class="card-gs-stamp">${{esc(art.gs_paper)}}</span>
          </div>
          <div>
            <div class="mono" style="font-size:10px; color:var(--muted); margin-bottom:5px; text-transform:uppercase;">
              ${{esc(art.ministry)}}
            </div>
            <h3 class="card-headline" onclick="openDrawerByPibId('${{cardKey}}')">
              ${{annotateRecallTokens(art.title)}}
            </h3>
            ${{renderCardDepthBody(art)}}
          </div>
        </div>
      </div>

      <div>
        <div class="card-visual-band">
          ${{renderVisualTelemetrySVG(art.visual_metric)}}
          <button class="nb-btn" onclick="toggleContextThread(this, '${{cardKey}}')">CONTEXT THREAD · 30D [▼]</button>
        </div>

        <div class="thread-drawer" id="thread-${{cardKey}}">
          <div class="mono" style="font-size:10px; font-weight:700; margin-bottom:6px; letter-spacing:0.06em;">
            EVOLUTION TIMELINE // LAST 30 DAYS
          </div>
          <div class="thread-track">
            ${{renderThreadNodes(art.context_thread || [])}}
          </div>
        </div>

        <div class="card-actions">
          <button class="nb-btn dark-active" onclick="openDrawerByPibId('${{cardKey}}')">READ DISPATCH →</button>
          <a class="nb-btn" href="${{esc(art.link)}}" target="_blank" rel="noopener">PRIMARY SOURCE ↗</a>
        </div>
      </div>
    </article>`;
}}

/* =========================================================
   SECTION VIEWS
   ========================================================= */
function renderCurrentView() {{
  const root = document.getElementById('main-workspace');
  if (!root) return;

  if (state.tab === 'static') {{
    root.innerHTML = renderStaticVault();
    return;
  }}
  if (state.tab === 'wildlife') {{
    root.innerHTML = renderWildlifeView();
    return;
  }}
  if (state.tab === 'atlas') {{
    root.innerHTML = renderAtlasView();
    setTimeout(initLeafletAtlas, 40);
    return;
  }}
  if (state.tab === 'quiz') {{
    root.innerHTML = renderQuizView();
    return;
  }}
  if (state.tab === 'ops') {{
    root.innerHTML = renderTelemetryOpsView();
    return;
  }}

  const list = state.filteredArticles;
  const showHero = (state.tab === 'pulse' && !state.search && state.gs === 'ALL' && state.source === 'ALL' && list.length > 0);
  let html = '';

  if (showHero) {{
    const lead = list[0];
    const impacts = PAYLOAD.impact_index || [];
    html += `
      <section class="bento-grid">
        <div class="bento-lead">
          <div>
            <div class="lead-meta">
              <div style="display:flex; gap:8px; align-items:center;">
                <span class="vermilion-tag">LEAD DISPATCH // 01</span>
                <span class="mono" style="font-weight:700;">${{esc(lead.gs_paper)}}</span>
              </div>
              <span class="mono" style="color:var(--muted);">${{esc(lead.source_name)}} · ${{esc(lead.published_date)}} · ${{esc(lead.read_time)}}</span>
            </div>

            <h2 class="lead-headline" onclick="openDrawerByPibId('${{esc(lead.pib_id)}}')">
              ${{annotateRecallTokens(lead.title)}}
            </h2>
          </div>

          <div class="lead-visual-grid">
            <div class="lead-img-frame" onclick="openDrawerByPibId('${{esc(lead.pib_id)}}')">
              <img src="${{esc(lead.image_url)}}" alt="${{esc(lead.title)}}" onerror="this.onerror=null;this.src='${{FALLBACK_IMG}}';" />
            </div>
            <div style="display:flex; flex-direction:column; justify-content:space-between;">
              <div>
                <div class="mono" style="font-size:10px; color:var(--muted); margin-bottom:6px; text-transform:uppercase;">
                  ${{esc(lead.ministry)}}
                </div>
                <p class="lead-deck">${{annotateRecallTokens(lead.summary)}}</p>
              </div>
              <div style="display:flex; gap:8px; flex-wrap:wrap; margin-top:12px;">
                <button class="nb-btn active" onclick="openDrawerByPibId('${{esc(lead.pib_id)}}')">OPEN READING DRAWER ↗</button>
                <a class="nb-btn" href="${{esc(lead.link)}}" target="_blank" rel="noopener">SOURCE</a>
              </div>
            </div>
          </div>
        </div>

        <div class="bento-right-stack">
          <div class="bento-briefing">
            <div>
              <div class="brief-header">
                <span style="font-weight:700;">🎙️ 60-SECOND BRIEFING TICKER</span>
                <span class="brief-timer" id="brief-timer">00:60</span>
              </div>
              <div class="brief-progress-track"><div class="brief-progress-fill" id="brief-progress"></div></div>
              <div class="brief-story-box" id="brief-box">
                <div class="brief-story-kicker" id="brief-kicker"></div>
                <h4 class="brief-story-title" id="brief-title"></h4>
                <p class="brief-story-text" id="brief-text"></p>
              </div>
            </div>
            <div class="brief-controls">
              <button class="nb-btn dark-active" id="btn-brief-play" onclick="toggleAudioBrief()">${{state.briefPlaying ? '⏸ PAUSE' : '▶ PLAY 60S BRIEF'}}</button>
              <button class="nb-btn" onclick="nextBrief(false)">⏭ NEXT</button>
              <button class="nb-btn" id="btn-brief-speed" onclick="cycleBriefSpeed()">${{state.briefRate}}X</button>
            </div>
          </div>

          <div class="bento-impact">
            <div class="impact-header">
              <span>GLOBAL &amp; NATIONAL IMPACT INDEX</span>
              <span style="color:var(--accent);">LIVE TELEMETRY</span>
            </div>
            ${{impacts.map(im => `
              <div class="impact-row" title="${{esc(im.label)}} (${{im.count}} dispatches)">
                <span>${{esc(im.code)}}</span>
                <div class="impact-bar-bg"><div class="impact-bar-fill" style="width:${{im.score}}%;"></div></div>
                <span style="text-align:right; font-weight:700;">${{im.score}}</span>
              </div>
            `).join('')}}
          </div>
        </div>
      </section>`;
  }}

  const feedItems = showHero ? list.slice(1) : list;
  const headingMap = {{
    'pulse': 'Daily Intelligence Stream',
    'national': 'National Policy & Governance Wire',
    'international': 'Global Desk & Bilateral Treaties',
    'karnataka': 'Karnataka State & KEA Special'
  }};

  html += `
    <div class="section-header-rule">
      <h2 class="section-title">${{headingMap[state.tab] || 'Dispatches'}}</h2>
      <span class="mono" style="font-size:11px; color:var(--muted);">SHOWING ${{feedItems.length}} ITEMS · DEPTH: ${{state.depth.toUpperCase()}}</span>
    </div>`;

  if (!feedItems.length) {{
    html += `<div class="swiss-box mono">NO DISPATCHES MATCH ACTIVE FILTERS. CLICK "RESET" OR CLEAR SEARCH.</div>`;
  }} else {{
    html += `<div class="articles-grid">${{feedItems.map((a, i) => renderDispatchCard(a, showHero ? i + 1 : i)).join('')}}</div>`;
  }}

  root.innerHTML = html;
  if (showHero) updateBriefingDisplay();
}}

/* Static Core Modules */
function renderStaticVault() {{
  return `
    <div class="section-header-rule">
      <h2 class="section-title">Static Core Vault [8–10 Q Weightage]</h2>
      <span class="mono" style="font-size:11px;">KARNATAKA BUDGET · SURVEY · SCHEMES</span>
    </div>
    <div class="swiss-grid-2">
      ${{PAYLOAD.static_modules.map((m, idx) => `
        <div class="swiss-box">
          <div class="mono" style="font-size:10px; color:var(--accent); font-weight:700; margin-bottom:6px;">
            MODULE 0${{idx+1}} // ${{esc(m.weightage)}}
          </div>
          <h3 class="serif" style="font-size:1.85rem; margin:0 0 14px 0;">${{esc(m.title)}}</h3>
          <div style="font-size:14px; line-height:1.75; color:var(--ink);">
            ${{m.pointers.map(p => `<div style="margin-bottom:8px;">${{annotateRecallTokens(p)}}</div>`).join('')}}
          </div>
        </div>
      `).join('')}}
    </div>`;
}}

/* Wildlife & Species View */
function renderWildlifeView() {{
  return `
    <div class="section-header-rule">
      <h2 class="section-title">Species &amp; Biodiversity Field Desk</h2>
      <span class="mono" style="font-size:11px;">IUCN RED LIST · WPA 1972 · CITES</span>
    </div>
    <div class="swiss-grid-2">
      ${{PAYLOAD.species.map(sp => `
        <div class="swiss-box" style="padding:0; overflow:hidden;">
          <div style="display:grid; grid-template-columns:220px 1fr; gap:0;">
            <img src="${{esc(sp.image_url)}}" alt="${{esc(sp.name)}}" style="width:100%; height:100%; min-height:220px; object-fit:cover; border-right:1px solid var(--border);" />
            <div style="padding:20px;">
              <div class="mono" style="font-size:10px; color:var(--accent); font-weight:700;">IUCN: ${{esc(sp.iucn_status)}} · ${{esc(sp.wpa_schedule)}}</div>
              <h3 class="serif" style="font-size:1.7rem; margin:6px 0 2px 0;">${{esc(sp.name)}}</h3>
              <div class="mono" style="font-size:11px; color:var(--muted); margin-bottom:10px;"><em>${{esc(sp.scientific_name)}}</em> · CITES ${{esc(sp.cites)}}</div>
              <p style="font-size:13.5px; line-height:1.55; margin:0 0 10px 0;"><strong>Habitat:</strong> ${{annotateRecallTokens(sp.karnataka_link)}}</p>
              <div class="deep-meta-box"><strong>EXAM TRIGGER:</strong> ${{annotateRecallTokens(sp.why_in_news)}}</div>
            </div>
          </div>
        </div>
      `).join('')}}
    </div>`;
}}

/* Interactive CARTO Atlas View */
function renderAtlasView() {{
  return `
    <div class="section-header-rule">
      <h2 class="section-title">CARTO Interactive Geographic Atlas</h2>
      <span class="mono" style="font-size:11px;">DYNAMIC RIVERS · MEGA DAMS · 31 KARNATAKA DISTRICTS</span>
    </div>
    <div id="chronicle-leaflet-map"></div>
    <div style="margin-top:28px;">
      <div class="section-header-rule">
        <h3 class="serif" style="font-size:1.7rem; margin:0;">31 Districts Directory &amp; Strategic Passes</h3>
        <span class="mono" style="font-size:11px;">KEA &amp; UPSC MAPPING</span>
      </div>
      <div class="swiss-grid-3">
        ${{PAYLOAD.india_hotspots.map(h => `
          <div class="swiss-box" style="padding:16px;">
            <div class="mono" style="font-size:10px; color:var(--accent); font-weight:700;">${{esc(h.category)}} · ${{h.lat}}, ${{h.lon}}</div>
            <h4 class="serif" style="font-size:1.35rem; margin:6px 0;">${{esc(h.name)}}</h4>
            <p style="font-size:13px; color:var(--muted); margin:0; line-height:1.5;">${{annotateRecallTokens(h.facts)}}</p>
          </div>
        `).join('')}}
      </div>
    </div>`;
}}

function initLeafletAtlas() {{
  const mapEl = document.getElementById('chronicle-leaflet-map');
  if (!mapEl || typeof L === 'undefined') return;
  if (state.leafletInstance) {{
    state.leafletInstance.remove();
    state.leafletInstance = null;
  }}

  const map = L.map('chronicle-leaflet-map', {{ center: [14.50, 75.80], zoom: 7 }});
  state.leafletInstance = map;
  const cartoKey = 'cb1_5hn1_1_f013b5b2fdc8c965315095a4';

  const voyager = L.tileLayer('https://{{s}}.basemaps.cartocdn.com/rastertiles/voyager/{{z}}/{{x}}/{{y}}{{r}}.png?api_key=' + cartoKey, {{ subdomains: 'abcd', maxZoom: 19 }}).addTo(map);
  const satellite = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{{z}}/{{y}}/{{x}}', {{ maxZoom: 18 }});
  const darkMatter = L.tileLayer('https://{{s}}.basemaps.cartocdn.com/dark_all/{{z}}/{{x}}/{{y}}{{r}}.png?api_key=' + cartoKey, {{ subdomains: 'abcd', maxZoom: 19 }});

  const riverLayer = L.layerGroup().addTo(map);
  const damLayer = L.layerGroup().addTo(map);
  const districtLayer = L.layerGroup().addTo(map);

  (MAP_DATA.rivers || []).forEach(r => {{
    const p = L.polyline(r.coords, {{ color: r.color, weight: r.weight, dashArray: '10, 6' }}).addTo(riverLayer);
    p.bindTooltip(`<b>${{esc(r.name)}}</b><br>${{esc(r.flow_dir)}}`, {{ sticky: true }});
  }});
  (MAP_DATA.dams || []).forEach(d => {{
    const m = L.circleMarker([d.lat, d.lon], {{ radius: 9, fillColor: '#FF3B00', color: '#111111', weight: 2, fillOpacity: 0.95 }}).addTo(damLayer);
    m.bindPopup(`<div style="max-width:250px;font-family:Inter,sans-serif;"><img src="${{esc(d.image)}}" style="width:100%;height:110px;object-fit:cover;margin-bottom:6px;border:1px solid #111;"><div style="font-weight:800;font-size:14px;">${{esc(d.name)}}</div><div style="font-size:11px;color:#FF3B00;font-weight:700;">River: ${{esc(d.river)}} · ${{esc(d.capacity)}}</div><p style="font-size:12px;margin:6px 0 0 0;">${{esc(d.news)}}</p></div>`);
  }});
  (MAP_DATA.districts || []).forEach(dt => {{
    const m = L.circleMarker([dt.lat, dt.lon], {{ radius: 6.5, fillColor: '#111111', color: '#F7F5F0', weight: 1.5, fillOpacity: 0.9 }}).addTo(districtLayer);
    m.bindTooltip(`<strong>${{esc(dt.name)}}</strong> (${{esc(dt.div)}})`, {{ sticky: true }});
    m.bindPopup(`<div style="max-width:250px;font-family:Inter,sans-serif;"><img src="${{esc(dt.img)}}" style="width:100%;height:110px;object-fit:cover;margin-bottom:6px;border:1px solid #111;"><div style="font-weight:800;font-size:14px;">${{esc(dt.name)}}</div><div style="font-size:11px;color:#555;">HQ: ${{esc(dt.hq)}} · ${{esc(dt.div)}} Div</div><p style="font-size:12px;margin:6px 0 0 0;">${{esc(dt.news)}}</p></div>`);
  }});

  L.control.layers(
    {{ "CARTO Voyager": voyager, "Satellite": satellite, "CARTO Dark": darkMatter }},
    {{ "Rivers": riverLayer, "Mega Dams": damLayer, "31 Districts": districtLayer }},
    {{ collapsed: false }}
  ).addTo(map);
}}

/* Interactive Practice Quiz View */
function selectQuizOpt(qId, optIdx) {{
  state.quizAnswers[qId] = optIdx;
  renderCurrentView();
}}

function renderQuizView() {{
  return `
    <div class="section-header-rule">
      <h2 class="section-title">Active Recall Practice Drill</h2>
      <span class="mono" style="font-size:11px;">KEA &amp; UPSC PRELIMS TESTBED</span>
    </div>
    <div style="display:flex; flex-direction:column; gap:20px;">
      ${{PAYLOAD.quiz.map(q => {{
        const picked = state.quizAnswers[q.id];
        const answered = picked !== undefined;
        return `
          <div class="swiss-box">
            <div class="mono" style="font-size:11px; color:var(--accent); font-weight:700; margin-bottom:8px;">QUESTION 0${{q.id}}</div>
            <p style="font-size:16px; font-weight:600; line-height:1.55; margin:0 0 14px 0; white-space:pre-line;">${{esc(q.question)}}</p>
            <div style="display:flex; flex-direction:column; gap:8px;">
              ${{q.options.map((opt, idx) => {{
                let cls = 'nb-btn';
                if (answered && idx === q.correct_index) cls += ' dark-active';
                else if (answered && idx === picked && idx !== q.correct_index) cls += ' active';
                return `<button class="${{cls}}" style="justify-content:flex-start; text-align:left; text-transform:none; font-family:var(--sans); font-size:13.5px; padding:10px 14px;" onclick="selectQuizOpt(${{q.id}}, ${{idx}})">${{esc(opt)}}</button>`;
              }}).join('')}}
            </div>
            ${{answered ? `<div class="deep-meta-box" style="margin-top:14px;"><strong>${{picked === q.correct_index ? '✓ CORRECT' : '✗ INCORRECT'}} — EXPLANATION:</strong><br>${{esc(q.explanation)}}</div>` : ''}}
          </div>`;
      }}).join('')}}
    </div>`;
}}

/* Pipeline Telemetry View */
function renderTelemetryOpsView() {{
  const total = PAYLOAD.articles.length;
  const sent = PAYLOAD.articles.filter(a => a.telegram_sent).length;
  return `
    <div class="section-header-rule">
      <h2 class="section-title">Wire Telemetry &amp; Overhead Assurance</h2>
      <span class="mono" style="font-size:11px;">DETERMINISTIC DEDUP · ONLINE MEDIA PIPELINE</span>
    </div>
    <div class="swiss-grid-3" style="margin-bottom:24px;">
      <div class="swiss-box">
        <div class="mono" style="font-size:10px; color:var(--muted);">INDEXED UNIQUE DISPATCHES</div>
        <div class="serif" style="font-size:3rem; color:var(--ink);">${{total}}</div>
      </div>
      <div class="swiss-box">
        <div class="mono" style="font-size:10px; color:var(--muted);">TELEGRAM DELIVERED (ONCE)</div>
        <div class="serif" style="font-size:3rem; color:var(--accent);">${{sent}}</div>
      </div>
      <div class="swiss-box">
        <div class="mono" style="font-size:10px; color:var(--muted);">DUPLICATE BLOCK STATUS</div>
        <div class="serif" style="font-size:2.2rem;">SHA-256 ACTIVE</div>
      </div>
    </div>
    <div class="swiss-box mono" style="font-size:12px; line-height:1.7;">
      <strong>OPENING PIPELINE CONTROLS:</strong> Click the top-left <strong>&gt;&gt;</strong> sidebar handle to run a manual <em>Fetch Latest News Online</em> cycle or trigger an <em>Overhead Media Repair Audit</em>.<br>
      <strong>DEDUP GUARANTEE:</strong> All RSS feeds use cross-restart SHA-256 canonical URL IDs + normalized headline matching + cooldown guards so published articles are never re-dumped on Telegram or UI reloads.
    </div>`;
}}

/* =========================================================
   MAGAZINE-GRADE READING DRAWER
   ========================================================= */
function openDrawerByPibId(pibId) {{
  const idx = PAYLOAD.articles.findIndex(a => a.pib_id === pibId);
  if (idx !== -1) openDrawerByIndex(idx, true);
}}

function openDrawerByIndex(idx, scrollTopReset) {{
  const art = PAYLOAD.articles[idx];
  if (!art) return;
  state.drawerIdx = idx;

  document.getElementById('drawer-kicker').textContent = `DISPATCH #${{String(idx + 1).padStart(2, '0')}} · ${{art.gs_paper.toUpperCase()}}`;
  document.getElementById('drawer-meta').textContent = `${{art.source_name.toUpperCase()}} · ${{art.published_date}} · ${{art.read_time}}`;

  let bodyBlock = '';
  if (state.depth === 'tldr') {{
    bodyBlock = `
      <div class="swiss-box" style="margin-bottom:20px;">
        <div class="mono" style="font-size:11px; color:var(--accent); font-weight:700; margin-bottom:10px;">TL;DR BRIEFING MODE //</div>
        <ul class="tldr-list" style="font-size:15.5px;">${{art.tldr_bullets.map(b => `<li>${{annotateRecallTokens(b)}}</li>`).join('')}}</ul>
      </div>`;
  }} else {{
    bodyBlock = `
      <p class="drawer-body drawer-dropcap">${{annotateRecallTokens(art.summary)}}</p>
      ${{state.depth === 'deep' ? `<div class="drawer-body" style="margin-top:18px; border-top:1px solid var(--hairline); padding-top:18px; white-space:pre-line;">${{annotateRecallTokens(art.deep_dive)}}</div>` : ''}}`;
  }}

  document.getElementById('drawer-content').innerHTML = `
    <div class="mono" style="font-size:11px; color:var(--muted); text-transform:uppercase;">${{esc(art.ministry)}} // ${{esc(art.sub_topic)}}</div>
    <h2 class="drawer-title">${{annotateRecallTokens(art.title)}}</h2>
    <img class="drawer-hero-img" src="${{esc(art.image_url)}}" alt="${{esc(art.title)}}" onerror="this.onerror=null;this.src='${{FALLBACK_IMG}}';" />
    ${{bodyBlock}}
    <div class="swiss-grid-2" style="margin-top:24px;">
      <div class="swiss-box" style="padding:16px;">
        <div class="mono" style="font-size:10px; color:var(--accent); font-weight:700; margin-bottom:6px;">🎯 KEY PRELIMS POINTERS</div>
        <div style="font-size:13.5px; line-height:1.6; white-space:pre-line;">${{annotateRecallTokens(art.prelims_facts)}}</div>
      </div>
      <div class="swiss-box" style="padding:16px;">
        <div class="mono" style="font-size:10px; font-weight:700; margin-bottom:6px;">💡 MAINS DIMENSIONS</div>
        <div style="font-size:13.5px; line-height:1.6;">${{annotateRecallTokens(art.mains_pointer)}}</div>
      </div>
    </div>
    <div class="swiss-box" style="margin-top:20px; background:var(--surface-alt);">
      <div class="mono" style="font-size:10px; font-weight:700; margin-bottom:10px;">30-DAY CONTEXT THREAD // STORY EVOLUTION</div>
      <div class="thread-track">${{renderThreadNodes(art.context_thread || [])}}</div>
    </div>
    <div style="margin-top:22px; display:flex; gap:10px; flex-wrap:wrap;">
      <a class="nb-btn active" href="${{esc(art.link)}}" target="_blank" rel="noopener">OPEN PRIMARY OFFICIAL SOURCE ↗</a>
    </div>
  `;

  document.getElementById('reading-drawer-wrap').classList.add('open');
  if (scrollTopReset) {{
    const sc = document.getElementById('drawer-scroll');
    sc.scrollTop = 0;
    updateDrawerScrollProgress();
  }}
}}

function stepDrawer(delta) {{
  if (state.drawerIdx === null) return;
  const next = (state.drawerIdx + delta + PAYLOAD.articles.length) % PAYLOAD.articles.length;
  openDrawerByIndex(next, true);
}}

function closeDrawer() {{
  document.getElementById('reading-drawer-wrap').classList.remove('open');
  state.drawerIdx = null;
}}

function updateDrawerScrollProgress() {{
  const sc = document.getElementById('drawer-scroll');
  const max = sc.scrollHeight - sc.clientHeight;
  const pct = max > 0 ? Math.min(100, Math.round((sc.scrollTop / max) * 100)) : 100;
  document.getElementById('drawer-progress').style.width = `${{pct}}%`;
}}

document.addEventListener('keydown', e => {{
  if (e.key === 'Escape' && state.drawerIdx !== null) closeDrawer();
}});

renderCurrentView();
</script>
</body>
</html>"""
