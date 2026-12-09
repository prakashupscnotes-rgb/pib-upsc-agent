# 🏛 PIB UPSC Agentic AI App

A 100% free, automated Agentic AI application that continuously monitors the **Press Information Bureau (PIB)** website, intelligently filters out exam-irrelevant noise, tags releases according to the **UPSC Civil Services Syllabus (GS-1, GS-2, GS-3, GS-4, Prelims)**, generates concise 60-word "Inshorts-style" summaries with Prelims/Mains pointers, and delivers them via **Telegram push notifications** and an **interactive Web Dashboard**, complete with direct clickable links to the original PIB releases.

---

## 🌟 Key Features

1. **Continuous Twice-Daily PIB & Press Monitoring**:
   - Fetches official English press releases from `pib.gov.in` plus PM India, Mann Ki Baat, Karnataka State News, The Hindu & Indian Express.
   - Built-in retry adapters, HTTP headers, and indexed SQLite + FTS5 deduplication.
2. **Multi-Stage Agentic AI (Powered by Google Gemini Flash Free Tier + Deterministic Fallback)**:
   - **Relevance Gatekeeper**: Drops routine protocol greetings, tabloid crime, local political spats, and minor notices.
   - **Syllabus Mapper**: Classifies news into GS-1, GS-2, GS-3, GS-4, or Prelims Pointer with pillar & sub-topic tags.
   - **Inshorts Summarizer & Statement MCQ Builder**: Generates 50–75 word summaries, Prelims facts with Static Linkage, Mains fodder, and daily UPSC/KEA statement MCQs.
3. **Dual Delivery Interface + Mobile Home Screen PWA**:
   - **Mobile Push (Telegram)**: Real-time HTML-safe cards bounded within 4,096 characters with direct PIB links.
   - **Web App (Streamlit)**: Cached dashboard with FTS5 keyword search, GS filters, per-profile GS Vault + Markdown/Anki CSV export, interactive Wildlife & Defence/Space explorers, Google Maps + automatic Leaflet/OpenStreetMap fallback, and `You to Upsc` mobile Home Screen icons (`manifest.webmanifest` & `apple-touch-icon`).
4. **100% Free 24/7 Cloud Automation**:
   - Includes a ready-to-use **GitHub Actions** workflow (`.github/workflows/monitor.yml`) that runs twice daily at **08:00 AM & 08:00 PM IST** (`30 2,14 * * *` UTC) and executes automated tests before syncing `pib_upsc.db`.

---

## 🚀 Quick Setup Guide

### 1. Install Dependencies
In your terminal or PowerShell inside `c:\pib notification`:
```bash
pip install -r requirements.txt
```

### 2. Configure Keys
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
Open `.env` and fill in:
```env
# 1. Free Gemini API Key: Get from https://aistudio.google.com/
GEMINI_API_KEY=your_gemini_api_key_here

# 2. Telegram Bot Token & Chat ID (Optional for web-only usage)
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here

# 3. Google Maps API Key (Optional; falls back to Leaflet/OpenStreetMap when omitted)
GOOGLE_MAPS_API_KEY=your_google_maps_api_key_here

# 4. Optional Admin PIN to lock Ops & manual sync buttons on public deployments
ADMIN_PIN=

# Twice-daily monitoring interval in minutes (720 = every 12 hours)
CHECK_INTERVAL_MINUTES=720
```

---

## 💻 How to Run

### Option A: Launch the Web Dashboard (Streamlit)
```bash
streamlit run web_app.py
```
- Open `http://localhost:8501`.
- On mobile Safari (iOS) or Chrome (Android), wait ~1–2 seconds for the page to finish loading and tap **Add to Home Screen** — the app installs with the **You to Upsc** logo.

### Option B: Run Continuous Background Monitor & Telegram Bot
```bash
python main.py
```
- Runs the twice-daily IST slot checker (`08:00 AM` and `08:00 PM` IST) and broadcasts UPSC-relevant items to Telegram.

### Option C: Run Automated Tests
```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

### Option D: 24/7 Cloud Automation (GitHub Actions)
1. Push this repository to GitHub.
2. Under **Settings > Secrets and variables > Actions**, add `GEMINI_API_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, and optionally `GOOGLE_MAPS_API_KEY`.
3. `.github/workflows/monitor.yml` runs automatically twice every day at 08:00 AM & 08:00 PM IST.

---

## 📁 Key File Structure

| File | Purpose |
| :--- | :--- |
| `web_app.py` / `streamlit_app.py` | Cached Streamlit dashboard, Shorts studio, Vault export & PWA integration |
| `main.py` | Twice-daily IST ingestion orchestrator & pipeline lock |
| `scraper.py` | PIB, PM India, Mann Ki Baat & newspaper RSS/HTML parser with HTTP retries |
| `agent.py` | Gemini Flash + deterministic UPSC/KEA classifier, MCQ builder & recall engine |
| `database.py` | SQLite WAL persistence, indexed deduplication, FTS5 search & per-profile Vault |
| `media_verifier.py` | Publisher/Commons image resolver & unverified-row auto-repair |
| `interactive_map.py` & `geography_atlas.py` | Google Maps + Leaflet river, Ramsar, district & live-news atlas |
| `wildlife_habitat.py` & `defence_space_catalog.py` | Interactive biome habitat canvas & Indian Defence/Nuclear/ISRO catalog |
| `thematic_assets.py` | Custom SVG art/cursors, launch video overlay & mobile PWA head bridge |
| `telegram_notifier.py` | 4,096-char-safe HTML formatter & Telegram dispatcher |
| `tests/test_app_suite.py` | Automated unit & integration tests |
