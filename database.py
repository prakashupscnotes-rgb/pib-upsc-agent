import sqlite3
import re
import json
from contextlib import contextmanager
from email.utils import parsedate_to_datetime
from datetime import datetime, timedelta, timezone
from typing import List, Dict, Optional, Any
import config

_DB_INITIALIZED = False


def get_connection():
    conn = sqlite3.connect(config.DB_PATH, timeout=20.0)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA synchronous=NORMAL")
        conn.execute("PRAGMA busy_timeout=15000")
    except Exception:
        pass
    return conn


@contextmanager
def db_session():
    """Safe SQLite context manager guaranteeing commit/rollback and connection closure."""
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def parse_published_timestamp(pub_date: str, created_at: str = "") -> str:
    """Parses PIB/RFC-2822/ISO date strings into a sortable UTC ISO-8601 timestamp string."""
    raw = (pub_date or "").strip()
    dt = None
    if raw:
        try:
            dt = parsedate_to_datetime(raw)
        except Exception:
            dt = None
        if dt is None:
            cleaned = re.sub(r"\s*by\s+PIB.*$", "", raw, flags=re.I).strip()
            cleaned = re.sub(r"^(?:Posted On:|Release ID:\s*\d+,?)\s*", "", cleaned, flags=re.I).strip()
            for fmt in (
                "%d %b %Y %I:%M%p",
                "%d %B %Y %I:%M%p",
                "%d %b %Y",
                "%d %B %Y",
                "%B %d, %Y",
                "%Y-%m-%dT%H:%M:%S",
                "%Y-%m-%d %H:%M:%S",
                "%Y-%m-%d",
            ):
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
        return ""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone(timedelta(hours=5, minutes=30)))
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")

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

def _fts_available(conn: sqlite3.Connection) -> bool:
    try:
        conn.execute("SELECT 1 FROM articles_fts LIMIT 1")
        return True
    except Exception:
        return False


def _sync_fts_article(c: sqlite3.Cursor, pib_id: str, title: str, short_summary: str, ministry: str, subject_group: str, sub_topic: str, raw_content: str):
    try:
        c.execute("DELETE FROM articles_fts WHERE pib_id = ?", (pib_id,))
        c.execute(
            "INSERT INTO articles_fts (pib_id, title, short_summary, ministry, subject_group, sub_topic, raw_content) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (pib_id, title or "", short_summary or "", ministry or "", subject_group or "", sub_topic or "", (raw_content or "")[:4000]),
        )
    except Exception:
        pass


def init_db(force: bool = False):
    global _DB_INITIALIZED
    if _DB_INITIALIZED and not force:
        return
    with db_session() as conn:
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
            CREATE TABLE IF NOT EXISTS user_vault (
                profile_id TEXT NOT NULL DEFAULT 'default',
                pib_id TEXT NOT NULL,
                saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                meta_json TEXT DEFAULT '',
                PRIMARY KEY (profile_id, pib_id)
            )
        """)
        # One-time migration of legacy global gs_vault into user_vault('default')
        try:
            cnt_uv = c.execute("SELECT COUNT(*) FROM user_vault").fetchone()[0]
            if cnt_uv == 0:
                c.execute(
                    "INSERT OR IGNORE INTO user_vault (profile_id, pib_id, saved_at, meta_json) "
                    "SELECT 'default', pib_id, saved_at, meta_json FROM gs_vault"
                )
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
        c.execute("""
            CREATE TABLE IF NOT EXISTS quiz_attempts (
                profile_id TEXT NOT NULL DEFAULT 'default',
                mcq_key TEXT NOT NULL,
                picked_option TEXT NOT NULL,
                is_correct INTEGER NOT NULL DEFAULT 0,
                answered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (profile_id, mcq_key)
            )
        """)
        for col, col_type in [
            ("subject_group", "TEXT DEFAULT 'General'"),
            ("main_pillar", "TEXT DEFAULT 'National'"),
            ("sub_topic", "TEXT DEFAULT 'General'"),
            ("source_name", "TEXT DEFAULT 'PIB (Official)'"),
            ("image_url", "TEXT DEFAULT ''"),
            ("image_verified", "INTEGER DEFAULT 1"),
            ("content_verified", "INTEGER DEFAULT 1"),
            ("norm_url", "TEXT DEFAULT ''"),
            ("norm_title", "TEXT DEFAULT ''"),
            ("published_ts", "TEXT DEFAULT ''"),
        ]:
            try:
                c.execute(f"ALTER TABLE articles ADD COLUMN {col} {col_type}")
            except Exception:
                pass

        # Backfill normalized lookup columns and sortable timestamps where empty
        c.execute(
            "SELECT id, link, title, published_date, created_at FROM articles "
            "WHERE norm_url IS NULL OR norm_url = '' OR norm_title IS NULL OR norm_title = '' OR published_ts IS NULL OR published_ts = ''"
        )
        missing_rows = c.fetchall()
        for r in missing_rows:
            nu = normalize_url(r["link"] or "")
            nt = normalize_title(r["title"] or "")
            pts = parse_published_timestamp(r["published_date"] or "", r["created_at"] or "")
            c.execute(
                "UPDATE articles SET norm_url = ?, norm_title = ?, published_ts = ? WHERE id = ?",
                (nu, nt, pts, r["id"]),
            )

        # Indexes for O(log N) deduplication and feed queries
        for idx_sql in [
            "CREATE INDEX IF NOT EXISTS idx_articles_rel_pub ON articles(is_relevant, published_ts DESC, id DESC)",
            "CREATE INDEX IF NOT EXISTS idx_articles_rel_pillar ON articles(is_relevant, main_pillar, gs_paper)",
            "CREATE INDEX IF NOT EXISTS idx_articles_norm_url ON articles(norm_url)",
            "CREATE INDEX IF NOT EXISTS idx_articles_norm_title ON articles(norm_title)",
            "CREATE INDEX IF NOT EXISTS idx_daily_mcqs_article ON daily_mcqs(article_pib_id)",
        ]:
            try:
                c.execute(idx_sql)
            except Exception:
                pass

        # SQLite FTS5 search index (auto-backfilled once)
        try:
            c.execute(
                "CREATE VIRTUAL TABLE IF NOT EXISTS articles_fts USING fts5("
                "pib_id UNINDEXED, title, short_summary, ministry, subject_group, sub_topic, raw_content)"
            )
            fts_cnt = c.execute("SELECT COUNT(*) FROM articles_fts").fetchone()[0]
            art_cnt = c.execute("SELECT COUNT(*) FROM articles").fetchone()[0]
            if art_cnt > 0 and fts_cnt == 0:
                c.execute(
                    "INSERT INTO articles_fts (pib_id, title, short_summary, ministry, subject_group, sub_topic, raw_content) "
                    "SELECT pib_id, COALESCE(title,''), COALESCE(short_summary,''), COALESCE(ministry,''), "
                    "COALESCE(subject_group,''), COALESCE(sub_topic,''), substr(COALESCE(raw_content,''), 1, 4000) FROM articles"
                )
        except Exception:
            pass
    _DB_INITIALIZED = True

def get_meta(key: str, default: str = "") -> str:
    init_db()
    with db_session() as conn:
        c = conn.cursor()
        c.execute("SELECT meta_value FROM pipeline_meta WHERE meta_key = ?", (key,))
        row = c.fetchone()
        return row["meta_value"] if row else default

def set_meta(key: str, value: str):
    init_db()
    with db_session() as conn:
        c = conn.cursor()
        c.execute(
            "INSERT INTO pipeline_meta (meta_key, meta_value) VALUES (?, ?) "
            "ON CONFLICT(meta_key) DO UPDATE SET meta_value = excluded.meta_value",
            (key, str(value))
        )

def is_article_processed(pib_id: str) -> bool:
    init_db()
    with db_session() as conn:
        c = conn.cursor()
        c.execute("SELECT 1 FROM articles WHERE pib_id = ?", (pib_id,))
        return c.fetchone() is not None

def register_seen(pib_id: str, link: str = "", title: str = ""):
    """Records raw RSS/PRID aliases (e.g., Hindi PRID before English redirect) so future cycles skip immediately."""
    init_db()
    with db_session() as conn:
        c = conn.cursor()
        keys = [k for k in [pib_id, normalize_url(link), normalize_title(title)] if k and len(k) >= 3]
        for k in keys:
            c.execute("INSERT OR IGNORE INTO seen_registry (seen_key) VALUES (?)", (k,))

def is_article_duplicate(pib_id: str, link: str = "", title: str = "") -> bool:
    """Checks seen_registry and indexed PRID/norm_url/norm_title columns so published stories never repeat."""
    init_db()
    norm_u = normalize_url(link)
    norm_t = normalize_title(title)
    with db_session() as conn:
        c = conn.cursor()
        for k in [pib_id, norm_u, norm_t if len(norm_t) >= 12 else ""]:
            if k:
                c.execute("SELECT 1 FROM seen_registry WHERE seen_key = ?", (k,))
                if c.fetchone():
                    return True

        c.execute("SELECT 1 FROM articles WHERE pib_id = ?", (pib_id,))
        if c.fetchone():
            return True

        if norm_u:
            c.execute("SELECT 1 FROM articles WHERE norm_url = ? LIMIT 1", (norm_u,))
            if c.fetchone():
                return True

        if norm_t and len(norm_t) >= 12:
            c.execute("SELECT 1 FROM articles WHERE norm_title = ? LIMIT 1", (norm_t,))
            if c.fetchone():
                return True
    return False

def was_telegram_sent(pib_id: str, link: str = "", title: str = "") -> bool:
    """Returns True if this article (by ID, canonical URL, or normalized title) was already broadcast."""
    init_db()
    norm_u = normalize_url(link)
    norm_t = normalize_title(title)
    with db_session() as conn:
        c = conn.cursor()
        c.execute("SELECT telegram_sent FROM articles WHERE pib_id = ?", (pib_id,))
        r = c.fetchone()
        if r and r["telegram_sent"] == 1:
            return True
        if norm_u:
            c.execute("SELECT 1 FROM articles WHERE telegram_sent = 1 AND norm_url = ? LIMIT 1", (norm_u,))
            if c.fetchone():
                return True
        if norm_t and len(norm_t) >= 12:
            c.execute("SELECT 1 FROM articles WHERE telegram_sent = 1 AND norm_title = ? LIMIT 1", (norm_t,))
            if c.fetchone():
                return True
    return False

def deduplicate_all() -> int:
    """Removes duplicate rows by canonical URL or normalized headline and prunes orphaned/irrelevant MCQs."""
    init_db()
    with db_session() as conn:
        c = conn.cursor()
        c.execute("SELECT id, pib_id, link, title, norm_url, norm_title, telegram_sent FROM articles ORDER BY telegram_sent DESC, id ASC")
        rows = c.fetchall()

        seen_urls = set()
        seen_titles = set()
        to_delete_ids = []
        to_delete_pids = []

        for r in rows:
            nu = r["norm_url"] or normalize_url(r["link"])
            nt = r["norm_title"] or normalize_title(r["title"])
            is_dup = False
            if nu and nu in seen_urls:
                is_dup = True
            if nt and len(nt) >= 12 and nt in seen_titles:
                is_dup = True

            if is_dup:
                to_delete_ids.append(r["id"])
                to_delete_pids.append(r["pib_id"])
            else:
                if nu:
                    seen_urls.add(nu)
                if nt and len(nt) >= 12:
                    seen_titles.add(nt)

        if to_delete_ids:
            placeholders = ",".join("?" for _ in to_delete_ids)
            c.execute(f"DELETE FROM articles WHERE id IN ({placeholders})", tuple(to_delete_ids))
            pid_ph = ",".join("?" for _ in to_delete_pids)
            try:
                c.execute(f"DELETE FROM articles_fts WHERE pib_id IN ({pid_ph})", tuple(to_delete_pids))
            except Exception:
                pass
            c.execute(f"DELETE FROM daily_mcqs WHERE article_pib_id IN ({pid_ph})", tuple(to_delete_pids))

        # Prune MCQs tied to articles marked irrelevant or missing
        c.execute(
            "DELETE FROM daily_mcqs WHERE article_pib_id != '' AND ("
            "article_pib_id NOT IN (SELECT pib_id FROM articles) OR "
            "article_pib_id IN (SELECT pib_id FROM articles WHERE is_relevant = 0))"
        )
        return len(to_delete_ids)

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
    init_db()
    raw_content = (raw_content or "")[:5000]
    norm_u = normalize_url(link)
    norm_t = normalize_title(title)
    pub_ts = parse_published_timestamp(published_date)
    with db_session() as conn:
        c = conn.cursor()
        # Prevent duplicate rows if canonical URL or normalized title already exists under another ID
        c.execute("SELECT 1 FROM articles WHERE pib_id = ?", (pib_id,))
        if not c.fetchone():
            if norm_u:
                row_u = c.execute("SELECT pib_id FROM articles WHERE norm_url = ? LIMIT 1", (norm_u,)).fetchone()
                if row_u:
                    pib_id = row_u["pib_id"]
            if norm_t and len(norm_t) >= 12:
                row_t = c.execute("SELECT pib_id FROM articles WHERE norm_title = ? LIMIT 1", (norm_t,)).fetchone()
                if row_t:
                    pib_id = row_t["pib_id"]

        c.execute("""
            INSERT INTO articles (
                pib_id, title, ministry, link, raw_content,
                is_relevant, gs_paper, subject_group, short_summary,
                prelims_facts, mains_pointer, published_date,
                main_pillar, sub_topic, source_name, image_url,
                image_verified, content_verified, norm_url, norm_title, published_ts
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, 1, ?, ?, ?)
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
                content_verified = 1,
                norm_url = excluded.norm_url,
                norm_title = excluded.norm_title,
                published_ts = CASE WHEN excluded.published_ts != '' THEN excluded.published_ts ELSE articles.published_ts END
        """, (
            pib_id, title, ministry, link, raw_content,
            1 if is_relevant else 0, gs_paper, subject_group, short_summary,
            prelims_facts, mains_pointer, published_date,
            main_pillar, sub_topic, source_name, image_url,
            norm_u, norm_t, pub_ts
        ))
        _sync_fts_article(c, pib_id, title, short_summary, ministry, subject_group, sub_topic, raw_content)
        return c.lastrowid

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
    init_db()
    nt = normalize_title(title)
    with db_session() as conn:
        c = conn.cursor()
        c.execute("""
            UPDATE articles SET
                title = ?,
                norm_title = ?,
                short_summary = ?,
                prelims_facts = ?,
                mains_pointer = ?,
                image_url = ?,
                image_verified = ?,
                content_verified = ?
            WHERE pib_id = ?
        """, (title, nt, short_summary, prelims_facts, mains_pointer, image_url, image_verified, content_verified, pib_id))
        row = c.execute("SELECT ministry, subject_group, sub_topic, raw_content FROM articles WHERE pib_id = ?", (pib_id,)).fetchone()
        if row:
            _sync_fts_article(c, pib_id, title, short_summary, row["ministry"], row["subject_group"], row["sub_topic"], row["raw_content"])

def mark_telegram_sent(pib_id: str):
    init_db()
    with db_session() as conn:
        conn.execute("UPDATE articles SET telegram_sent = 1 WHERE pib_id = ?", (pib_id,))

def update_article_image(pib_id: str, image_url: str):
    """Persists a verified image URL to the database."""
    init_db()
    with db_session() as conn:
        conn.execute("UPDATE articles SET image_url = ?, image_verified = 1 WHERE pib_id = ?", (image_url, pib_id))

def get_unsent_relevant_articles() -> List[Dict]:
    init_db()
    with db_session() as conn:
        rows = conn.execute(
            "SELECT * FROM articles WHERE is_relevant = 1 AND telegram_sent = 0 ORDER BY id ASC"
        ).fetchall()
        return [dict(r) for r in rows]

_LIGHT_ARTICLE_COLS = (
    "id, pib_id, title, ministry, link, is_relevant, gs_paper, subject_group, "
    "short_summary, prelims_facts, mains_pointer, telegram_sent, published_date, "
    "created_at, main_pillar, sub_topic, source_name, image_url, image_verified, "
    "content_verified, norm_url, norm_title, published_ts"
)


def get_article_raw_content(pib_id: str) -> str:
    """Lazily fetches full article text for a single expanded card so list queries stay lightweight."""
    if not pib_id:
        return ""
    init_db()
    with db_session() as conn:
        row = conn.execute("SELECT raw_content FROM articles WHERE pib_id = ? LIMIT 1", (str(pib_id),)).fetchone()
        return str(row["raw_content"] or "") if row else ""


def checkpoint_and_vacuum() -> int:
    """Truncates WAL and compacts the SQLite file, returning the resulting size in bytes."""
    init_db()
    db_path = config.DB_PATH
    with db_session() as conn:
        try:
            if _fts_available(conn):
                conn.execute("INSERT INTO articles_fts(articles_fts) VALUES('optimize')")
        except Exception:
            pass
        try:
            conn.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        except Exception:
            pass
    import sqlite3 as _sqlite3
    vc = _sqlite3.connect(str(db_path), timeout=30.0)
    try:
        vc.execute("VACUUM")
        vc.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    finally:
        vc.close()
    return db_path.stat().st_size if db_path.exists() else 0


def get_recent_articles(
    limit: int = 50,
    gs_filter: Optional[str] = None,
    subject_filter: Optional[str] = None,
    search_query: Optional[str] = None,
    pillar_filter: Optional[str] = None,
    sub_topic_filter: Optional[str] = None,
    date_filter: Optional[str] = None,
    source_filter: Optional[str] = None,
    sort_by: str = "published",
    include_raw_content: bool = True,
) -> List[Dict]:
    init_db()
    cols = "*" if include_raw_content else _LIGHT_ARTICLE_COLS
    with db_session() as conn:
        c = conn.cursor()
        query = f"SELECT {cols} FROM articles WHERE is_relevant = 1"
        params: List[Any] = []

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
            iso_prefix = ""
            try:
                dt_parsed = datetime.strptime(date_filter.strip(), "%d %b %Y")
                iso_prefix = dt_parsed.strftime("%Y-%m-%d")
            except Exception:
                iso_prefix = ""
            if iso_prefix:
                query += " AND (published_date LIKE ? OR published_ts LIKE ?)"
                params.extend([f"%{date_filter}%", f"{iso_prefix}%"])
            else:
                query += " AND published_date LIKE ?"
                params.append(f"%{date_filter}%")

        if search_query:
            clean_terms = re.findall(r"[A-Za-z0-9]{2,}", search_query)
            used_fts = False
            if clean_terms and _fts_available(conn):
                fts_expr = " AND ".join(f'"{t}"*' for t in clean_terms[:6])
                try:
                    fts_rows = c.execute(
                        "SELECT pib_id FROM articles_fts WHERE articles_fts MATCH ? LIMIT 250",
                        (fts_expr,),
                    ).fetchall()
                    matched_pids = [r["pib_id"] for r in fts_rows]
                    if matched_pids:
                        ph = ",".join("?" for _ in matched_pids)
                        query += f" AND pib_id IN ({ph})"
                        params.extend(matched_pids)
                    else:
                        return []
                    used_fts = True
                except Exception:
                    used_fts = False
            if not used_fts:
                query += " AND (title LIKE ? OR short_summary LIKE ? OR ministry LIKE ? OR subject_group LIKE ? OR sub_topic LIKE ?)"
                term = f"%{search_query}%"
                params.extend([term, term, term, term, term])

        if sort_by == "ingested":
            query += " ORDER BY id DESC LIMIT ?"
        else:
            query += " ORDER BY COALESCE(NULLIF(published_ts, ''), created_at) DESC, id DESC LIMIT ?"
        params.append(limit * 2)

        c.execute(query, tuple(params))
        rows = c.fetchall()

    # Filter out any lingering Hindi or mojibake releases
    clean_articles = []
    for r in rows:
        d = dict(r)
        t = d.get("title", "")
        if any('\u0900' <= char <= '\u0d7f' for char in t) or "à¤" in t:
            continue
        clean_articles.append(d)
        if len(clean_articles) >= limit:
            break

    return clean_articles

def get_dashboard_stats() -> Dict[str, Any]:
    """Returns analytics for visual charts on the dashboard."""
    init_db()
    with db_session() as conn:
        c = conn.cursor()
        c.execute("SELECT main_pillar, COUNT(*) FROM articles WHERE is_relevant = 1 GROUP BY main_pillar")
        pillar_counts = dict(c.fetchall())

        c.execute("SELECT gs_paper, COUNT(*) FROM articles WHERE is_relevant = 1 GROUP BY gs_paper")
        gs_counts = dict(c.fetchall())

        c.execute("SELECT subject_group, COUNT(*) FROM articles WHERE is_relevant = 1 GROUP BY subject_group")
        subject_counts = dict(c.fetchall())

        c.execute("SELECT ministry, COUNT(*) FROM articles WHERE is_relevant = 1 GROUP BY ministry ORDER BY COUNT(*) DESC LIMIT 8")
        ministry_counts = dict(c.fetchall())

        return {
            "pillars": pillar_counts,
            "gs_papers": gs_counts,
            "subjects": subject_counts,
            "ministries": ministry_counts,
            "top_ministries": ministry_counts
        }


def _ist_today_str() -> str:
    return (datetime.utcnow() + timedelta(hours=5, minutes=30)).strftime("%Y-%m-%d")


def _norm_profile(profile_id: Optional[str]) -> str:
    raw = re.sub(r"[^a-zA-Z0-9_\-]", "", (profile_id or "default").strip().lower())
    return raw[:32] or "default"


def _meta_key_for(profile_id: str, base_key: str) -> str:
    p = _norm_profile(profile_id)
    return base_key if p == "default" else f"prof:{p}:{base_key}"


def toggle_vault_item(pib_id: str, custom_card: Optional[Dict[str, Any]] = None, profile_id: str = "default") -> bool:
    """Saves or removes an article, Wildlife species, or Ramsar site in the profile's GS Vault."""
    if not pib_id:
        return False
    init_db()
    prof = _norm_profile(profile_id)
    with db_session() as conn:
        c = conn.cursor()
        c.execute("SELECT 1 FROM user_vault WHERE profile_id = ? AND pib_id = ?", (prof, pib_id))
        exists = c.fetchone() is not None
        if exists:
            c.execute("DELETE FROM user_vault WHERE profile_id = ? AND pib_id = ?", (prof, pib_id))
            if prof == "default":
                c.execute("DELETE FROM gs_vault WHERE pib_id = ?", (pib_id,))
            return False
        meta_str = json.dumps(custom_card, ensure_ascii=False) if custom_card else ""
        c.execute("INSERT OR REPLACE INTO user_vault (profile_id, pib_id, meta_json) VALUES (?, ?, ?)", (prof, pib_id, meta_str))
        if prof == "default":
            c.execute("INSERT OR REPLACE INTO gs_vault (pib_id, meta_json) VALUES (?, ?)", (pib_id, meta_str))
        return True


def upsert_vault_item(pib_id: str, custom_card: Optional[Dict[str, Any]] = None, profile_id: str = "default") -> bool:
    """Idempotently ensures an item is saved in the profile's GS Vault."""
    if not pib_id:
        return False
    init_db()
    prof = _norm_profile(profile_id)
    meta_str = json.dumps(custom_card, ensure_ascii=False) if custom_card else ""
    with db_session() as conn:
        conn.execute("INSERT OR IGNORE INTO user_vault (profile_id, pib_id, meta_json) VALUES (?, ?, ?)", (prof, pib_id, meta_str))
        if prof == "default":
            conn.execute("INSERT OR IGNORE INTO gs_vault (pib_id, meta_json) VALUES (?, ?)", (pib_id, meta_str))
    return True


def remove_vault_item(pib_id: str, profile_id: str = "default") -> bool:
    """Idempotently removes an item from the profile's GS Vault."""
    if not pib_id:
        return False
    init_db()
    prof = _norm_profile(profile_id)
    with db_session() as conn:
        conn.execute("DELETE FROM user_vault WHERE profile_id = ? AND pib_id = ?", (prof, pib_id))
        if prof == "default":
            conn.execute("DELETE FROM gs_vault WHERE pib_id = ?", (pib_id,))
    return True


def get_profile_pref(pref_key: str, default: str = "", profile_id: str = "default") -> str:
    return get_meta(_meta_key_for(profile_id, f"pref_{pref_key}"), default)


def set_profile_pref(pref_key: str, value: str, profile_id: str = "default"):
    set_meta(_meta_key_for(profile_id, f"pref_{pref_key}"), value)


def save_quiz_attempt(mcq_key: str, picked_option: str, is_correct: bool, profile_id: str = "default"):
    if not mcq_key:
        return
    init_db()
    prof = _norm_profile(profile_id)
    with db_session() as conn:
        conn.execute(
            """
            INSERT INTO quiz_attempts (profile_id, mcq_key, picked_option, is_correct, answered_at)
            VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(profile_id, mcq_key) DO UPDATE SET
                picked_option = excluded.picked_option,
                is_correct = excluded.is_correct,
                answered_at = CURRENT_TIMESTAMP
            """,
            (prof, str(mcq_key), str(picked_option), 1 if is_correct else 0),
        )


def get_quiz_attempts(profile_id: str = "default") -> Dict[str, str]:
    init_db()
    prof = _norm_profile(profile_id)
    with db_session() as conn:
        rows = conn.execute(
            "SELECT mcq_key, picked_option FROM quiz_attempts WHERE profile_id = ?",
            (prof,),
        ).fetchall()
    return {r["mcq_key"]: r["picked_option"] for r in rows}


def clear_quiz_attempts(profile_id: str = "default"):
    init_db()
    prof = _norm_profile(profile_id)
    with db_session() as conn:
        conn.execute("DELETE FROM quiz_attempts WHERE profile_id = ?", (prof,))


def get_vault_pib_ids(profile_id: str = "default") -> set:
    init_db()
    prof = _norm_profile(profile_id)
    with db_session() as conn:
        rows = conn.execute("SELECT pib_id FROM user_vault WHERE profile_id = ?", (prof,)).fetchall()
        return {r["pib_id"] for r in rows}


def get_vault_articles(profile_id: str = "default") -> List[Dict]:
    init_db()
    prof = _norm_profile(profile_id)
    with db_session() as conn:
        rows = conn.execute("""
            SELECT v.pib_id AS v_id, v.meta_json AS v_meta, v.saved_at AS v_saved, a.*
            FROM user_vault v
            LEFT JOIN articles a ON a.pib_id = v.pib_id
            WHERE v.profile_id = ?
            ORDER BY v.saved_at DESC
        """, (prof,)).fetchall()
    out = []
    for r in rows:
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
    return out


def record_mastered_item(item_key: str, profile_id: str = "default") -> Dict[str, Any]:
    """Marks a card/MCQ as mastered for today's 12-item quota and maintains daily study streak."""
    today = _ist_today_str()
    yesterday = (datetime.utcnow() + timedelta(hours=5, minutes=30) - timedelta(days=1)).strftime("%Y-%m-%d")
    saved_date = get_meta(_meta_key_for(profile_id, "quota_date"), "")
    raw_list = get_meta(_meta_key_for(profile_id, "quota_mastered_ids"), "[]")
    try:
        ids = json.loads(raw_list) if saved_date == today else []
    except Exception:
        ids = []

    if item_key and item_key not in ids:
        ids.append(item_key)
    set_meta(_meta_key_for(profile_id, "quota_date"), today)
    set_meta(_meta_key_for(profile_id, "quota_mastered_ids"), json.dumps(ids))

    streak_key = _meta_key_for(profile_id, "streak_days")
    last_streak_key = _meta_key_for(profile_id, "streak_last_date")
    streak_raw = int(get_meta(streak_key, "1") or "1")
    last_streak_day = get_meta(last_streak_key, "")
    if last_streak_day != today:
        if last_streak_day == yesterday:
            streak_raw += 1
        elif not last_streak_day:
            streak_raw = max(1, streak_raw)
        else:
            streak_raw = 1
        set_meta(streak_key, str(streak_raw))
        set_meta(last_streak_key, today)

    return {"mastered_ids": set(ids), "quota_count": min(12, len(ids)), "streak_days": streak_raw}


def get_daily_habit_state(profile_id: str = "default") -> Dict[str, Any]:
    """Returns today's mastery quota progress, daily streak, and saved GS Vault count."""
    today = _ist_today_str()
    saved_date = get_meta(_meta_key_for(profile_id, "quota_date"), "")
    raw_list = get_meta(_meta_key_for(profile_id, "quota_mastered_ids"), "[]")
    try:
        ids = set(json.loads(raw_list)) if saved_date == today else set()
    except Exception:
        ids = set()
    streak_days = int(get_meta(_meta_key_for(profile_id, "streak_days"), "1") or "1")
    vault_ids = get_vault_pib_ids(profile_id=profile_id)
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
    with db_session() as conn:
        row = conn.execute("SELECT image_url FROM media_hd_cache WHERE query_key = ?", (query_key.strip().lower(),)).fetchone()
        return row["image_url"] if row else None


def save_cached_hd_image(query_key: str, image_url: str):
    if not query_key or not image_url:
        return
    init_db()
    with db_session() as conn:
        conn.execute(
            "INSERT INTO media_hd_cache (query_key, image_url, updated_at) VALUES (?, ?, CURRENT_TIMESTAMP) "
            "ON CONFLICT(query_key) DO UPDATE SET image_url = excluded.image_url, updated_at = CURRENT_TIMESTAMP",
            (query_key.strip().lower(), image_url.strip())
        )


def save_daily_mcq(mcq: Dict[str, Any]) -> bool:
    """Persists a freshly generated statement-based UPSC/KEA MCQ linked to an ingested article."""
    if not mcq or not mcq.get("mcq_id") or not mcq.get("question") or not mcq.get("options"):
        return False
    init_db()
    with db_session() as conn:
        conn.execute(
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
    return True


def get_latest_daily_mcqs(limit: int = 30, subject_filter: Optional[str] = None) -> List[Dict[str, Any]]:
    """Fetches newest generated Current Affairs MCQs whose source articles remain exam-relevant."""
    init_db()
    query = """
        SELECT m.* FROM daily_mcqs m
        LEFT JOIN articles a ON m.article_pib_id = a.pib_id
        WHERE (m.article_pib_id = '' OR m.article_pib_id IS NULL OR a.is_relevant = 1)
    """
    params: List[Any] = []
    if subject_filter and subject_filter not in ("All", "All Subjects"):
        query += " AND (m.subject_group LIKE ? OR m.tag LIKE ?)"
        params.extend([f"%{subject_filter}%", f"%{subject_filter}%"])
    query += " ORDER BY m.id DESC LIMIT ?"
    params.append(limit)
    with db_session() as conn:
        rows = conn.execute(query, tuple(params)).fetchall()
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
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT a.* FROM articles a
            LEFT JOIN daily_mcqs m ON a.pib_id = m.article_pib_id
            WHERE a.is_relevant = 1 AND m.id IS NULL
            ORDER BY COALESCE(NULLIF(a.published_ts, ''), a.created_at) DESC, a.id DESC
            LIMIT ?
            """,
            (limit * 2,),
        ).fetchall()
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
