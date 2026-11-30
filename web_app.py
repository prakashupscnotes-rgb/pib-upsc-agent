import os
import time
import threading
import importlib
import streamlit as st
import streamlit.components.v1 as components
import database
import interactive_map
import media_verifier
import chronicle_data
import chronicle_ui

importlib.reload(database)
importlib.reload(interactive_map)
importlib.reload(media_verifier)
importlib.reload(chronicle_data)
importlib.reload(chronicle_ui)

st.set_page_config(
    page_title="CHRONICLE // PULSE | Intelligence Wire",
    page_icon="◉",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Edge-to-edge full-viewport layout for CHRONICLE // PULSE (keeps slim sidebar handle visible at top-left)
st.markdown("""
<style>
    header[data-testid="stHeader"] {
        background: transparent !important;
        height: 2.2rem !important;
        z-index: 10000 !important;
    }
    [data-testid="stToolbar"] {
        display: none !important;
    }
    .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    section[data-testid="stMain"] .stElementContainer iframe,
    section.main iframe {
        width: 100% !important;
        height: 100vh !important;
        min-height: 100vh !important;
        border: none !important;
        display: block !important;
    }
    [data-testid="stSidebar"] {
        background-color: #F7F5F0 !important;
        border-right: 1px solid #111111 !important;
        color: #111111 !important;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] label {
        color: #111111 !important;
        font-family: 'Inter', sans-serif !important;
    }
</style>
""", unsafe_allow_html=True)

database.init_db()


def start_cloud_background_monitor():
    """
    Runs twice-daily intelligence collection in background thread with strict 4-hour cooldown,
    so Render container sleep/wake restarts NEVER re-scrape or repeat old items.
    """
    def monitor_loop():
        time.sleep(5)
        try:
            import main
            while True:
                main.run_pipeline(force=False, cooldown_seconds=14400)
                time.sleep(43200)
        except Exception as ex:
            print(f"[Cloud Monitor] Notice: {ex}")

    if not hasattr(st, "_pib_cloud_monitor_started"):
        st._pib_cloud_monitor_started = True
        worker = threading.Thread(target=monitor_loop, daemon=True, name="ChroniclePulseWorker")
        worker.start()


start_cloud_background_monitor()

# Slim Sidebar Utility Drawer ("WIRE OPS")
with st.sidebar:
    st.markdown("### ◉ CHRONICLE // PULSE")
    st.caption("WIRE OPS · @youtoupsc Intelligence Engine")
    if os.path.exists("logo.png"):
        st.image("logo.png", width=96)

    if st.button("🔄 Fetch Latest News Online", use_container_width=True, type="primary"):
        with st.spinner("Scanning PIB, PM India, The Hindu, Express & Karnataka (Strict Dedup Active)..."):
            try:
                import main
                res = main.run_pipeline(force=True)
                st.success(f"Synced! New unique dispatches: {res.get('processed', 0)}")
                st.rerun()
            except Exception as e:
                st.warning(f"Fetch notice: {e}")

    if st.button("🛡️ Run Overhead Online Media Audit", use_container_width=True):
        with st.spinner("Verifying and resolving online imagery across all dispatches..."):
            try:
                audit_res = media_verifier.OverheadInspector.audit_and_repair_all(force_reverify_images=True)
                st.success(f"Audited {audit_res['total']} items ({audit_res['repaired_images']} updated online).")
                st.rerun()
            except Exception as e:
                st.warning(f"Audit notice: {e}")

    if st.button("🧹 Deduplicate Wire Database", use_container_width=True):
        removed = database.deduplicate_all()
        st.info(f"Removed {removed} duplicate row(s). Database clean.")
        if removed > 0:
            st.rerun()

    st.markdown("---")
    conn = database.get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*), SUM(CASE WHEN telegram_sent=1 THEN 1 ELSE 0 END) FROM articles WHERE is_relevant=1")
    cnt_row = cur.fetchone()
    conn.close()
    st.metric("Unique Dispatches", cnt_row[0] if cnt_row else 0)
    st.metric("Telegram Sent (Once)", cnt_row[1] if cnt_row and cnt_row[1] else 0)
    st.caption("Open 24/7: https://pib-upsc-agent.onrender.com")

# Build fresh structured payload & render CHRONICLE // PULSE interface
portal_payload = chronicle_data.build_portal_payload(limit=90)
map_payload = interactive_map.get_map_data()
full_html = chronicle_ui.render_chronicle_html(portal_payload, map_payload)
components.html(full_html, height=900, scrolling=True)
