import sqlite3
import re
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Any
import config

def get_connection():
    conn = sqlite3.connect(config.DB_PATH, timeout=20.0)
    conn.row_factory = sqlite3.Row
    return conn

def normalize_url(url: str) -> str:
    """Normalizes article URLs to prevent duplicates across http/https, query params, or trailing slashes."""
    if not url:
        return ""
    u = url.strip().lower()
    if "pib.gov.in" in u:
        m = re.search(r"prid=(\d+)", u)
        if m:
            return f"pib:{m.group(1)}"
    u = re.sub(r"^https?://(www\.)?", "", u)
    u = re.sub(r"[?#].*$", "", u).rstrip("/")
    return u

def normalize_title(title: str) -> str:
    """Normalizes headline text to detect identical releases published on multiple feeds."""
    if not title:
        return ""
    t = re.sub(r"[\u0900-\u0d7f]", "", title).lower()
    t = re.sub(r"[^a-z0-9]+", " ", t).strip()
    return t

def init_db():
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pib_id TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            ministry TEXT,
            link TEXT NOT NULL,
            raw_content TEXT,
            is_relevant INTEGER DEFAULT 0,
            gs_paper TEXT,
            subject_group TEXT DEFAULT 'General',
            short_summary TEXT,
            prelims_facts TEXT,
            mains_pointer TEXT,
            telegram_sent INTEGER DEFAULT 0,
            published_date TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS pipeline_meta (
            meta_key TEXT PRIMARY KEY,
            meta_value TEXT
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS seen_registry (
            seen_key TEXT PRIMARY KEY
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS gs_vault (
            pib_id TEXT PRIMARY KEY,
            saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            meta_json TEXT DEFAULT ''
        )
    """)
    try:
        c.execute("ALTER TABLE gs_vault ADD COLUMN meta_json TEXT DEFAULT ''")
    except Exception:
        pass
    c.execute("""
        CREATE TABLE IF NOT EXISTS media_hd_cache (
            query_key TEXT PRIMARY KEY,
            image_url TEXT NOT NULL,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS daily_mcqs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mcq_id TEXT UNIQUE NOT NULL,
            article_pib_id TEXT,
            tag TEXT NOT NULL,
            subject_group TEXT DEFAULT 'General',
            question TEXT NOT NULL,
            options_json TEXT NOT NULL,
            correct_index INTEGER NOT NULL DEFAULT 0,
            explanation TEXT NOT NULL,
            source_title TEXT DEFAULT '',
            published_date TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    # Add columns if upgrading existing database
    for col, col_type in [
        ("subject_group", "TEXT DEFAULT 'General'"),
        ("main_pillar", "TEXT DEFAULT 'National'"),
        ("sub_topic", "TEXT DEFAULT 'General'"),
        ("source_name", "TEXT DEFAULT 'PIB (Official)'"),
        ("image_url", "TEXT DEFAULT ''"),
        ("image_verified", "INTEGER DEFAULT 1"),
        ("content_verified", "INTEGER DEFAULT 1")
    ]:
        try:
            c.execute(f"ALTER TABLE articles ADD COLUMN {col} {col_type}")
        except Exception:
            pass
    conn.commit()
    conn.close()

def get_meta(key: str, default: str = "") -> str:
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT meta_value FROM pipeline_meta WHERE meta_key = ?", (key,))
    row = c.fetchone()
    conn.close()
    return row["meta_value"] if row else default

def set_meta(key: str, value: str):
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "INSERT INTO pipeline_meta (meta_key, meta_value) VALUES (?, ?) "
        "ON CONFLICT(meta_key) DO UPDATE SET meta_value = excluded.meta_value",
        (key, str(value))
    )
    conn.commit()
    conn.close()

def is_article_processed(pib_id: str) -> bool:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT 1 FROM articles WHERE pib_id = ?", (pib_id,))
    row = c.fetchone()
    conn.close()
    return row is not None

def register_seen(pib_id: str, link: str = "", title: str = ""):
    """Records raw RSS/PRID aliases (e.g., Hindi PRID before English redirect) so future cycles skip immediately."""
    init_db()
    conn = get_connection()
    c = conn.cursor()
    keys = [k for k in [pib_id, normalize_url(link), normalize_title(title)] if k and len(k) >= 3]
    for k in keys:
        c.execute("INSERT OR IGNORE INTO seen_registry (seen_key) VALUES (?)", (k,))
    conn.commit()
    conn.close()

def is_article_duplicate(pib_id: str, link: str = "", title: str = "") -> bool:
    """Checks seen_registry, PRID, canonical link, and normalized headline so published stories never repeat."""
    conn = get_connection()
    c = conn.cursor()
    norm_u = normalize_url(link)
    norm_t = normalize_title(title)

    for k in [pib_id, norm_u, norm_t if len(norm_t) >= 12 else ""]:
        if k:
            try:
                c.execute("SELECT 1 FROM seen_registry WHERE seen_key = ?", (k,))
                if c.fetchone():
                    conn.close()
                    return True
            except Exception:
                pass

    c.execute("SELECT 1 FROM articles WHERE pib_id = ?", (pib_id,))
    if c.fetchone():
        conn.close()
        return True

    if norm_u or (norm_t and len(norm_t) >= 12):
        c.execute("SELECT link, title FROM articles")
        for row in c.fetchall():
            if norm_u and normalize_url(row["link"]) == norm_u:
                conn.close()
                return True
            if norm_t and len(norm_t) >= 12 and normalize_title(row["title"]) == norm_t:
                conn.close()
                return True

    conn.close()
    return False

def was_telegram_sent(pib_id: str, link: str = "", title: str = "") -> bool:
    """Returns True if this article (by ID, canonical URL, or normalized title) was already broadcast."""
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT telegram_sent FROM articles WHERE pib_id = ?", (pib_id,))
    r = c.fetchone()
    if r and r["telegram_sent"] == 1:
        conn.close()
        return True

    norm_u = normalize_url(link)
    norm_t = normalize_title(title)
    c.execute("SELECT link, title FROM articles WHERE telegram_sent = 1")
    for row in c.fetchall():
        if norm_u and normalize_url(row["link"]) == norm_u:
            conn.close()
            return True
        if norm_t and len(norm_t) >= 12 and normalize_title(row["title"]) == norm_t:
            conn.close()
            return True

    conn.close()
    return False

def deduplicate_all() -> int:
    """Removes any duplicate rows by canonical URL or normalized headline, preserving telegram_sent flags."""
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id, pib_id, link, title, telegram_sent FROM articles ORDER BY telegram_sent DESC, id ASC")
    rows = c.fetchall()

    seen_urls = set()
    seen_titles = set()
    to_delete = []

    for r in rows:
        nu = normalize_url(r["link"])
        nt = normalize_title(r["title"])
        is_dup = False
        if nu and nu in seen_urls:
            is_dup = True
        if nt and len(nt) >= 12 and nt in seen_titles:
            is_dup = True

        if is_dup:
            to_delete.append(r["id"])
        else:
            if nu:
                seen_urls.add(nu)
            if nt and len(nt) >= 12:
                seen_titles.add(nt)

    if to_delete:
        placeholders = ",".join("?" for _ in to_delete)
        c.execute(f"DELETE FROM articles WHERE id IN ({placeholders})", tuple(to_delete))
        conn.commit()
    conn.close()
    return len(to_delete)

def save_article(
    pib_id: str,
    title: str,
    ministry: str,
    link: str,
    raw_content: str,
    is_relevant: bool,
    gs_paper: str = "",
    subject_group: str = "General",
    short_summary: str = "",
    prelims_facts: str = "",
    mains_pointer: str = "",
    published_date: str = "",
    main_pillar: str = "National",
    sub_topic: str = "General",
    source_name: str = "PIB (Official)",
    image_url: str = ""
) -> int:
    conn = get_connection()
    c = conn.cursor()
    # Prevent duplicate rows if canonical URL or normalized title already exists under another ID
    norm_u = normalize_url(link)
    norm_t = normalize_title(title)
    c.execute("SELECT pib_id, link, title FROM articles")
    for existing in c.fetchall():
        if existing["pib_id"] == pib_id:
            break
        if (norm_u and normalize_url(existing["link"]) == norm_u) or (norm_t and len(norm_t) >= 12 and normalize_title(existing["title"]) == norm_t):
            pib_id = existing["pib_id"]
            break
    c.execute("""
        INSERT INTO articles (
            pib_id, title, ministry, link, raw_content,
            is_relevant, gs_paper, subject_group, short_summary,
            prelims_facts, mains_pointer, published_date,
            main_pillar, sub_topic, source_name, image_url,
            image_verified, content_verified
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, 1)
        ON CONFLICT(pib_id) DO UPDATE SET
            is_relevant = excluded.is_relevant,
            gs_paper = excluded.gs_paper,
            subject_group = excluded.subject_group,
            short_summary = excluded.short_summary,
            prelims_facts = excluded.prelims_facts,
            mains_pointer = excluded.mains_pointer,
            main_pillar = excluded.main_pillar,
            sub_topic = excluded.sub_topic,
            source_name = excluded.source_name,
            image_url = CASE WHEN excluded.image_url != '' THEN excluded.image_url ELSE articles.image_url END,
            image_verified = 1,
            content_verified = 1
    """, (
        pib_id, title, ministry, link, raw_content,
        1 if is_relevant else 0, gs_paper, subject_group, short_summary,
        prelims_facts, mains_pointer, published_date,
        main_pillar, sub_topic, source_name, image_url
    ))
    conn.commit()
    inserted_id = c.lastrowid
    conn.close()
    return inserted_id

def update_article_verification(
    pib_id: str,
    title: str,
    short_summary: str,
    prelims_facts: str,
    mains_pointer: str,
    image_url: str,
    image_verified: int = 1,
    content_verified: int = 1
):
    """Updates an article after passing through the Overhead Flow Path Inspector."""
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        UPDATE articles SET
            title = ?,
            short_summary = ?,
            prelims_facts = ?,
            mains_pointer = ?,
            image_url = ?,
            image_verified = ?,
            content_verified = ?
        WHERE pib_id = ?
    """, (title, short_summary, prelims_facts, mains_pointer, image_url, image_verified, content_verified, pib_id))
    conn.commit()
    conn.close()

def mark_telegram_sent(pib_id: str):
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE articles SET telegram_sent = 1 WHERE pib_id = ?", (pib_id,))
    conn.commit()
    conn.close()

def update_article_image(pib_id: str, image_url: str):
    """Persists a verified image URL to the database."""
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE articles SET image_url = ?, image_verified = 1 WHERE pib_id = ?", (image_url, pib_id))
    conn.commit()
    conn.close()

def get_unsent_relevant_articles() -> List[Dict]:
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT * FROM articles 
        WHERE is_relevant = 1 AND telegram_sent = 0
        ORDER BY id ASC
    """)
    rows = c.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_recent_articles(
    limit: int = 50,
    gs_filter: Optional[str] = None,
    subject_filter: Optional[str] = None,
    search_query: Optional[str] = None,
    pillar_filter: Optional[str] = None,
    sub_topic_filter: Optional[str] = None,
    date_filter: Optional[str] = None,
    source_filter: Optional[str] = None
) -> List[Dict]:
    conn = get_connection()
    c = conn.cursor()
    query = "SELECT * FROM articles WHERE is_relevant = 1"
    params = []

    if source_filter and source_filter != "All Sources":
        s_clean = source_filter.split("(")[0].strip()
        query += " AND source_name LIKE ?"
        params.append(f"%{s_clean}%")

    if pillar_filter and pillar_filter != "All":
        query += " AND main_pillar LIKE ?"
        params.append(f"%{pillar_filter}%")

    if sub_topic_filter and sub_topic_filter != "All":
        query += " AND (sub_topic LIKE ? OR subject_group LIKE ?)"
        params.extend([f"%{sub_topic_filter}%", f"%{sub_topic_filter}%"])

    if gs_filter and gs_filter != "All":
        if gs_filter.strip().upper() == "KEA":
            query += " AND (main_pillar LIKE '%Karnataka%' OR source_name LIKE '%Karnataka%' OR title LIKE '%Karnataka%')"
        else:
            query += " AND gs_paper LIKE ?"
            params.append(f"%{gs_filter}%")

    if subject_filter and subject_filter != "All Subjects":
        query += " AND (subject_group LIKE ? OR sub_topic LIKE ?)"
        params.extend([f"%{subject_filter}%", f"%{subject_filter}%"])

    if date_filter and date_filter != "All Dates":
        if "28 Nov" in date_filter:
            query += " AND (published_date LIKE '%28 Nov%' OR published_date LIKE '%November 28%')"
        elif "27 Nov" in date_filter:
            query += " AND (published_date LIKE '%27 Nov%' OR published_date LIKE '%November 27%')"
        else:
            query += " AND published_date LIKE ?"
            params.append(f"%{date_filter}%")

    if search_query:
        query += " AND (title LIKE ? OR short_summary LIKE ? OR ministry LIKE ? OR subject_group LIKE ? OR sub_topic LIKE ?)"
        term = f"%{search_query}%"
        params.extend([term, term, term, term, term])

    query += " ORDER BY id DESC LIMIT ?"
    params.append(limit * 2)

    c.execute(query, tuple(params))
    rows = c.fetchall()
    conn.close()

    # Filter out any lingering Hindi or mojibake releases
    clean_articles = []
    for r in rows:
        d = dict(r)
        t = d.get("title", "")
        # If title has Devanagari or mojibake symbols, skip
        if any('\u0900' <= char <= '\u0d7f' for char in t) or "à¤" in t:
            continue
        clean_articles.append(d)
        if len(clean_articles) >= limit:
            break

    return clean_articles

def get_dashboard_stats() -> Dict[str, Any]:
    """Returns analytics for visual charts on the dashboard."""
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT main_pillar, COUNT(*) FROM articles WHERE is_relevant = 1 GROUP BY main_pillar")
    pillar_counts = dict(c.fetchall())

    c.execute("SELECT gs_paper, COUNT(*) FROM articles WHERE is_relevant = 1 GROUP BY gs_paper")
    gs_counts = dict(c.fetchall())

    c.execute("SELECT subject_group, COUNT(*) FROM articles WHERE is_relevant = 1 GROUP BY subject_group")
    subject_counts = dict(c.fetchall())

    c.execute("SELECT ministry, COUNT(*) FROM articles WHERE is_relevant = 1 GROUP BY ministry ORDER BY COUNT(*) DESC LIMIT 8")
    ministry_counts = dict(c.fetchall())

    conn.close()
    return {
        "pillars": pillar_counts,
        "gs_papers": gs_counts,
        "subjects": subject_counts,
        "ministries": ministry_counts,
        "top_ministries": ministry_counts
    }


def _ist_today_str() -> str:
    return (datetime.utcnow() + timedelta(hours=5, minutes=30)).strftime("%Y-%m-%d")


def toggle_vault_item(pib_id: str, custom_card: Optional[Dict[str, Any]] = None) -> bool:
    """Saves or removes an article, Wildlife species, or Ramsar site in GS Vault; returns new saved state."""
    if not pib_id:
        return False
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT 1 FROM gs_vault WHERE pib_id = ?", (pib_id,))
    exists = c.fetchone() is not None
    if exists:
        c.execute("DELETE FROM gs_vault WHERE pib_id = ?", (pib_id,))
        saved = False
    else:
        meta_str = json.dumps(custom_card, ensure_ascii=False) if custom_card else ""
        c.execute("INSERT OR REPLACE INTO gs_vault (pib_id, meta_json) VALUES (?, ?)", (pib_id, meta_str))
        saved = True
    conn.commit()
    conn.close()
    return saved


def get_vault_pib_ids() -> set:
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT pib_id FROM gs_vault")
    res = {r["pib_id"] for r in c.fetchall()}
    conn.close()
    return res


def get_vault_articles() -> List[Dict]:
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT v.pib_id AS v_id, v.meta_json AS v_meta, v.saved_at AS v_saved, a.*
        FROM gs_vault v
        LEFT JOIN articles a ON a.pib_id = v.pib_id
        ORDER BY v.saved_at DESC
    """)
    out = []
    for r in c.fetchall():
        d = dict(r)
        if d.get("title"):
            out.append(d)
        elif d.get("v_meta"):
            try:
                custom = json.loads(d["v_meta"])
                custom.setdefault("pib_id", d["v_id"])
                out.append(custom)
            except Exception:
                pass
    conn.close()
    return out


def record_mastered_item(item_key: str) -> Dict[str, Any]:
    """Marks a card/MCQ as mastered for today's 12-item quota and maintains daily study streak."""
    today = _ist_today_str()
    yesterday = (datetime.utcnow() + timedelta(hours=5, minutes=30) - timedelta(days=1)).strftime("%Y-%m-%d")
    saved_date = get_meta("quota_date", "")
    raw_list = get_meta("quota_mastered_ids", "[]")
    try:
        ids = json.loads(raw_list) if saved_date == today else []
    except Exception:
        ids = []

    if item_key and item_key not in ids:
        ids.append(item_key)
    set_meta("quota_date", today)
    set_meta("quota_mastered_ids", json.dumps(ids))

    streak_raw = int(get_meta("streak_days", "1") or "1")
    last_streak_day = get_meta("streak_last_date", "")
    if last_streak_day != today:
        if last_streak_day == yesterday:
            streak_raw += 1
        elif not last_streak_day:
            streak_raw = max(1, streak_raw)
        else:
            streak_raw = 1
        set_meta("streak_days", str(streak_raw))
        set_meta("streak_last_date", today)

    return {"mastered_ids": set(ids), "quota_count": min(12, len(ids)), "streak_days": streak_raw}


def get_daily_habit_state() -> Dict[str, Any]:
    """Returns today's mastery quota progress, daily streak, and saved GS Vault count."""
    today = _ist_today_str()
    saved_date = get_meta("quota_date", "")
    raw_list = get_meta("quota_mastered_ids", "[]")
    try:
        ids = set(json.loads(raw_list)) if saved_date == today else set()
    except Exception:
        ids = set()
    streak_days = int(get_meta("streak_days", "1") or "1")
    vault_ids = get_vault_pib_ids()
    return {
        "mastered_ids": ids,
        "quota_count": min(12, len(ids)),
        "quota_target": 12,
        "streak_days": max(1, streak_days),
        "vault_ids": vault_ids,
    }


def get_cached_hd_image(query_key: str) -> Optional[str]:
    if not query_key:
        return None
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT image_url FROM media_hd_cache WHERE query_key = ?", (query_key.strip().lower(),))
    row = c.fetchone()
    conn.close()
    return row["image_url"] if row else None


def save_cached_hd_image(query_key: str, image_url: str):
    if not query_key or not image_url:
        return
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "INSERT INTO media_hd_cache (query_key, image_url, updated_at) VALUES (?, ?, CURRENT_TIMESTAMP) "
        "ON CONFLICT(query_key) DO UPDATE SET image_url = excluded.image_url, updated_at = CURRENT_TIMESTAMP",
        (query_key.strip().lower(), image_url.strip())
    )
    conn.commit()
    conn.close()


def save_daily_mcq(mcq: Dict[str, Any]) -> bool:
    """Persists a freshly generated statement-based UPSC/KEA MCQ linked to an ingested article."""
    if not mcq or not mcq.get("mcq_id") or not mcq.get("question") or not mcq.get("options"):
        return False
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        """
        INSERT INTO daily_mcqs (
            mcq_id, article_pib_id, tag, subject_group, question,
            options_json, correct_index, explanation, source_title, published_date
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(mcq_id) DO UPDATE SET
            tag = excluded.tag,
            subject_group = excluded.subject_group,
            question = excluded.question,
            options_json = excluded.options_json,
            correct_index = excluded.correct_index,
            explanation = excluded.explanation,
            source_title = excluded.source_title,
            published_date = excluded.published_date
        """,
        (
            str(mcq["mcq_id"]),
            str(mcq.get("article_pib_id") or ""),
            str(mcq.get("tag") or "FRESH CURRENT AFFAIRS"),
            str(mcq.get("subject_group") or "General"),
            str(mcq["question"]),
            json.dumps(list(mcq["options"]), ensure_ascii=False),
            int(mcq.get("correct_index", 0)),
            str(mcq.get("explanation") or ""),
            str(mcq.get("source_title") or ""),
            str(mcq.get("published_date") or ""),
        ),
    )
    conn.commit()
    conn.close()
    return True


def get_latest_daily_mcqs(limit: int = 30, subject_filter: Optional[str] = None) -> List[Dict[str, Any]]:
    """Fetches newest generated Current Affairs MCQs ordered latest-first."""
    init_db()
    conn = get_connection()
    c = conn.cursor()
    query = "SELECT * FROM daily_mcqs"
    params: List[Any] = []
    if subject_filter and subject_filter not in ("All", "All Subjects"):
        query += " WHERE subject_group LIKE ? OR tag LIKE ?"
        params.extend([f"%{subject_filter}%", f"%{subject_filter}%"])
    query += " ORDER BY id DESC LIMIT ?"
    params.append(limit)
    c.execute(query, tuple(params))
    rows = c.fetchall()
    conn.close()
    results = []
    for r in rows:
        try:
            opts = json.loads(r["options_json"])
        except Exception:
            opts = []
        if not isinstance(opts, list) or len(opts) < 2:
            continue
        results.append(
            {
                "id": r["mcq_id"],
                "article_pib_id": r["article_pib_id"] or "",
                "tag": r["tag"],
                "subject_group": r["subject_group"] or "General",
                "question": r["question"],
                "options": opts,
                "correct_index": int(r["correct_index"] or 0),
                "explanation": r["explanation"] or "",
                "source_title": r["source_title"] or "",
                "published_date": r["published_date"] or "",
                "created_at": r["created_at"] or "",
            }
        )
    return results


def get_articles_missing_mcqs(limit: int = 12) -> List[Dict[str, Any]]:
    """Returns newest relevant English articles that do not yet have a dynamic daily MCQ."""
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        """
        SELECT a.* FROM articles a
        LEFT JOIN daily_mcqs m ON a.pib_id = m.article_pib_id
        WHERE a.is_relevant = 1 AND m.id IS NULL
        ORDER BY a.id DESC
        LIMIT ?
        """,
        (limit * 2,),
    )
    rows = c.fetchall()
    conn.close()
    out = []
    for r in rows:
        d = dict(r)
        t = d.get("title", "")
        if any("\u0900" <= ch <= "\u0d7f" for ch in t) or "à¤" in t:
            continue
        out.append(d)
        if len(out) >= limit:
            break
    return out


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully at", config.DB_PATH)
