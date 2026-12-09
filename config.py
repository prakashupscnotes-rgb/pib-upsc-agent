import os
import sys
from pathlib import Path

# Load .env file safely without requiring python-dotenv
BASE_DIR = Path(__file__).resolve().parent
env_file = BASE_DIR / ".env"

if env_file.exists():
    try:
        from dotenv import load_dotenv
        load_dotenv(env_file)
    except ImportError:
        # Fallback basic .env parser
        with open(env_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, val = line.split("=", 1)
                    os.environ.setdefault(key.strip(), val.strip())

def _get_secret(key: str, default: str = "") -> str:
    """Reads secrets from environment/.env first, then safely falls back to Streamlit Cloud st.secrets."""
    val = os.getenv(key)
    if val:
        return val.strip()
    if "streamlit" in sys.modules:
        try:
            import streamlit as st
            from streamlit.runtime.scriptrunner import get_script_run_ctx
            if get_script_run_ctx() is not None:
                sec_val = st.secrets.get(key, "")
                if sec_val:
                    sec_str = str(sec_val).strip()
                    os.environ.setdefault(key, sec_str)
                    return sec_str
        except Exception:
            pass
    return default


# API Keys & Secrets
GEMINI_API_KEY = _get_secret("GEMINI_API_KEY", "")
TELEGRAM_BOT_TOKEN = _get_secret("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = _get_secret("TELEGRAM_CHAT_ID", "")
GOOGLE_MAPS_API_KEY = _get_secret("GOOGLE_MAPS_API_KEY", "")
ADMIN_PIN = _get_secret("ADMIN_PIN", "")

# Gemini models ordered by preference (free-tier Flash models)
GEMINI_MODELS = ("gemini-2.5-flash", "gemini-2.0-flash", "gemini-flash-latest")

# Database path
DB_PATH = BASE_DIR / "pib_upsc.db"

# Scraper Settings
PIB_BASE_URL = "https://pib.gov.in"
PIB_ALL_RELEASES_URL = "https://pib.gov.in/allRel.aspx"
PIB_RSS_ENGLISH = "https://pib.gov.in/RssMain.aspx?ModId=6&Lang=1"

# Request Headers to avoid 403 Forbidden
BROWSER_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9,hi;q=0.8",
    "Referer": "https://pib.gov.in/",
    "Connection": "keep-alive",
}

# Twice-daily automatic extraction schedule (08:00 AM IST & 08:00 PM IST -> every 12h / 720m)
EXTRACTION_TIMES_IST = ("08:00", "20:00")
CHECK_INTERVAL_MINUTES = int(os.getenv("CHECK_INTERVAL_MINUTES", "720"))
