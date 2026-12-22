import re
import hashlib
import urllib.parse
from typing import List, Dict, Optional
import config

def deterministic_id(prefix: str, unique_key: str) -> str:
    """Generates a deterministic SHA-256 ID invariant across restarts (fixes PYTHONHASHSEED randomization)."""
    raw = (unique_key or "").strip().lower()
    if "pib.gov.in" in raw:
        m = re.search(r"prid=(\d+)", raw)
        if m:
            return m.group(1)
    norm = re.sub(r"[?#].*$", "", raw).rstrip("/") or raw
    digest = hashlib.sha256(norm.encode("utf-8")).hexdigest()[:10]
    return f"{prefix}_{digest}"

try:
    import requests
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
    from bs4 import BeautifulSoup
    THIRD_PARTY_SCRAPER_AVAILABLE = True
except ImportError:
    import urllib.request
    import xml.etree.ElementTree as ET
    THIRD_PARTY_SCRAPER_AVAILABLE = False

def ensure_english_pib_url(url: str) -> str:
    """Ensures the PIB URL points to PressReleasePage.aspx and forces lang=1."""
    if not url:
        return url
    # Convert internal iframe page to standard release page
    url = url.replace("PressReleaseIframePage.aspx", "PressReleasePage.aspx")
    # Force lang=1
    if "lang=" in url.lower():
        url = re.sub(r"lang=\d+", "lang=1", url, flags=re.IGNORECASE)
    elif "pib.gov.in" in url:
        sep = "&" if "?" in url else "?"
        url = f"{url}{sep}lang=1"
    return url

def clean_date_string(date_raw: str) -> str:
    """Cleans Hindi and metadata prefixes from PIB date strings to produce clean English dates."""
    if not date_raw:
        return ""
    d = date_raw.strip()
    d = re.sub(r"^Release ID:\s*\d+,?\s*", "", d, flags=re.IGNORECASE)
    d = re.sub(r"^Posted On:\s*", "", d, flags=re.IGNORECASE)
    d = re.sub(r"^प्रविष्टि\s*तिथि:\s*", "", d, flags=re.IGNORECASE)
    d = re.sub(r"\s+", " ", d).strip()
    return d

def extract_media_from_xml_node(item_elem) -> str:
    """Extracts authentic news photographs from media:content, media:thumbnail, or enclosure in RSS."""
    namespaces = {
        'media': 'http://search.yahoo.com/mrss/',
        'content': 'http://purl.org/rss/1.0/modules/content/'
    }
    try:
        mc = item_elem.find('media:content', namespaces)
        if mc is not None and mc.get('url'):
            return mc.get('url').strip()
    except Exception:
        pass
    try:
        mt = item_elem.find('media:thumbnail', namespaces)
        if mt is not None and mt.get('url'):
            return mt.get('url').strip()
    except Exception:
        pass
    try:
        enc = item_elem.find('enclosure')
        if enc is not None and enc.get('url'):
            return enc.get('url').strip()
    except Exception:
        pass
    for child in item_elem:
        tag_lower = child.tag.lower()
        if ('content' in tag_lower or 'thumbnail' in tag_lower) and child.get('url'):
            u = child.get('url').strip()
            if any(ext in u.lower() for ext in ['.jpg', '.jpeg', '.png', '.webp', '.gif']) or 'image' in child.get('medium', ''):
                return u
    desc = item_elem.findtext('description') or ''
    m = re.search(r'<img[^>]+src=["\'](http[^"\']+)["\']', desc, re.I)
    if m:
        return m.group(1).strip()
    return ""

GENERIC_IMG_BLACKLIST = [
    "logo", "icon", "blank", "spacer", "placeholder", "avatar",
    "editorialleadimg", "specificdocs/photo/", "favicon", "sprite",
    "default-image", "default_img", "default_thumbnail",
    "theme/images/og-image", "thehindu.com/theme/", "1x1"
]

PAYWALL_NOISE = [
    "you don't have any active subscription",
    "you don’t have any active subscription",
    "subscribed with another email",
    "logout and login with that one",
    "account subscription benefits alongside premium stories",
    "subscription benefits alongside premium stories",
    "subscribe now to read",
    "already a subscriber? sign in",
    "sign in to continue reading",
    "create a free account",
    "unlock unlimited access",
    "you have exhausted your free articles",
    "to continue reading this article",
    "read the rest of this story",
    "this article is only available for subscribers",
    "to enjoy additional benefits",
    "additional subscription benefits",
    "need help with your subscription",
    "stories from beyond the binary",
    "please sign in to",
    "register for free",
    "free trial",
    "express premium",
    "unlock these with subscription",
    "opinions and more",
    "the view from india",
    "looking at world affairs from the indian perspective",
    "first day first show",
    "science for all",
    "sign up for free",
    "newsletter from the hindu",
    "get curated updates",
    "read our e-paper",
    "today's cache",
    "your download of the top 5 technology stories of the day",
    "decoding the headlines with facts, figures, and numbers",
    "at the cutting edge of education and careers",
    "ramya kannan writes to you",
    "the hindu on books",
    "books of the week, reviews, excerpts",
    "first day first show",
    "get the latest cinema",
    "follow us on",
    "photo credit:",
    "note: please take this",
    "if not in print",
    "pls take online",
    "byline for online only",
    "for online only",
]

_CAMELCASE_WHITELIST = {
    "youtube", "mygov", "digilocker", "linkedin", "github", "whatsapp",
    "esanjeevani", "egramswaraj", "epanchayat", "ecourts", "eshram",
    "laqshya", "paytm", "phonepe", "chatgpt", "openai", "deepseek",
    "iphone", "ipad", "macbook", "bharatnet", "astrosat", "chandrayaan",
    "powerpoint", "javascript", "wordpress", "mastercard", "playstore",
}


def fix_concatenated_words(text: str) -> str:
    """Separates concatenated HTML tag boundaries (e.g. 'HealthAyush' -> 'Health. Ayush') without breaking MyGov/YouTube."""
    if not text:
        return ""
    text = re.sub(r"\btakessuo\b", "takes suo", text, flags=re.IGNORECASE)
    text = re.sub(r"\bmotucognizance\b", "motu cognizance", text, flags=re.IGNORECASE)

    def _repl(match: re.Match) -> str:
        full_tok = match.group(0)
        if full_tok.lower() in _CAMELCASE_WHITELIST:
            return full_tok
        prefix = match.group(1)
        # Keep short prefixes like iPhone, eGov, MyGov, McDonald, MacBook, DePaul intact
        if len(prefix) < 4:
            return full_tok
        return f"{prefix}. {match.group(2)}"

    return re.sub(r"\b([A-Za-z][a-z]{0,23})([A-Z][a-z]{2,}\w*)\b", _repl, text)


def clean_paywall_and_whitespace(text: str) -> str:
    """Removes paywall nag banners and collapses abnormal spacing safely."""
    if not text:
        return ""
    text = re.sub(r"\(\s*note:\s*please take this[^)]*\)", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"\b[A-Za-z ]{0,24}\bbyline for online only\b[.!]?", " ", text, flags=re.IGNORECASE)
    for noise in PAYWALL_NOISE:
        text = re.sub(re.escape(noise) + r"[^\n.!?]*[.!?]?(?:\s*\n|$)?", " ", text, flags=re.IGNORECASE)
    text = fix_concatenated_words(text)
    text = re.sub(r'[ \t]+', ' ', text)
    return text.strip()

def extract_media_from_soup(soup, base_url: str) -> str:
    """Extracts authentic event/newsroom photographs (og:image, twitter:image, userfiles) while skipping generic banners/logos."""
    if not soup:
        return ""

    # 1. Check Content Body Photos FIRST for PIB (prefer userfiles/image over generic specificdocs stamps)
    body_elem = soup.find("div", class_=re.compile(r"innertrans|release-text|content-area|article-body|story-body", re.IGNORECASE))
    if not body_elem:
        body_elem = soup.find("article") or soup

    for img in body_elem.find_all("img"):
        src = img.get("src") or img.get("data-src") or ""
        if not src:
            continue
        full_src = urllib.parse.urljoin(base_url, src)
        src_lower = full_src.lower()
        if any(skip in src_lower for skip in GENERIC_IMG_BLACKLIST + ["arrow", "banner", "btn", "flag", "facebook", "twitter", "social"]):
            continue
        if any(ok in src_lower for ok in ["userfiles/image", "writereaddata/userfiles", "alternates/landscape", "wp-content/uploads"]):
            return full_src

    # 2. Meta OpenGraph or Twitter Image
    for meta_tag in [
        soup.find("meta", property="og:image"),
        soup.find("meta", attrs={"name": "twitter:image"}),
        soup.find("meta", property="twitter:image"),
    ]:
        if meta_tag and meta_tag.get("content"):
            candidate = urllib.parse.urljoin(base_url, meta_tag.get("content").strip())
            cand_l = candidate.lower()
            if candidate.startswith("http") and not any(x in cand_l for x in GENERIC_IMG_BLACKLIST):
                return candidate

    # 3. Remaining Article Body Photos
    for img in body_elem.find_all("img"):
        src = img.get("src") or img.get("data-src") or ""
        if not src:
            continue
        full_src = urllib.parse.urljoin(base_url, src)
        src_lower = full_src.lower()
        if any(skip in src_lower for skip in GENERIC_IMG_BLACKLIST + ["arrow", "banner", "btn", "flag", "facebook", "twitter", "social", ".svg"]):
            continue
        if any(ok in src_lower for ok in ["photo", "upload", "wp-content", "image", "media", ".jpg", ".jpeg", ".png", ".webp"]):
            return full_src

    return ""

class PIBScraper:
    def __init__(self):
        if THIRD_PARTY_SCRAPER_AVAILABLE:
            self.session = requests.Session()
            self.session.headers.update(config.BROWSER_HEADERS)
            retry_cfg = Retry(
                total=3,
                backoff_factor=0.5,
                status_forcelist=[429, 500, 502, 503, 504],
                allowed_methods=["GET", "HEAD"],
            )
            adapter = HTTPAdapter(max_retries=retry_cfg)
            self.session.mount("https://", adapter)
            self.session.mount("http://", adapter)
        else:
            self.session = None

    @staticmethod
    def _extract_html_date(soup, fallback: str = "") -> str:
        """Attempts to parse a real publication date from common meta/time/PMIndia elements."""
        if soup is None:
            return fallback
        for meta in [
            soup.find("meta", property="article:published_time"),
            soup.find("meta", attrs={"name": "pubdate"}),
            soup.find("meta", attrs={"name": "publish-date"}),
        ]:
            if meta and meta.get("content"):
                return clean_date_string(meta.get("content")[:25])
        time_el = soup.find("time") or soup.find(class_=re.compile(r"date|time|posted", re.I))
        if time_el:
            txt = clean_date_string(time_el.get_text(" ", strip=True))
            if re.search(r"\d{4}", txt):
                return txt[:40]
        return fallback

    def _make_request(self, url: str) -> Optional[str]:
        try:
            if THIRD_PARTY_SCRAPER_AVAILABLE and self.session:
                resp = self.session.get(url, timeout=15)
                if resp.status_code == 200:
                    raw = resp.content.decode("utf-8", errors="ignore").lstrip("\ufeff \t\r\n")
                    return raw
            else:
                import urllib.request
                req = urllib.request.Request(url, headers=config.BROWSER_HEADERS)
                with urllib.request.urlopen(req, timeout=15) as resp:
                    return resp.read().decode("utf-8", errors="ignore").lstrip("\ufeff \t\r\n")
        except Exception as e:
            print(f"[Scraper] Request failed for {url}: {e}")
            return None

    def extract_prid_from_url(self, url: str) -> Optional[str]:
        match = re.search(r"PRID=(\d+)", url, re.IGNORECASE)
        return match.group(1) if match else None

    def fetch_latest_releases_from_rss(self) -> List[Dict]:
        """Fetches the latest PIB releases from the official English RSS feed with media extraction."""
        releases = []
        raw_xml = self._make_request(config.PIB_RSS_ENGLISH)
        if not raw_xml:
            print("[Scraper] Empty RSS feed response.")
            return releases

        try:
            import xml.etree.ElementTree as ET
            root = ET.fromstring(raw_xml)
            channel = root.find("channel")
            if channel is not None:
                for item in channel.findall("item"):
                    title = (item.findtext("title") or "Untitled").strip()
                    link = (item.findtext("link") or "").strip()
                    pub_date = (item.findtext("pubDate") or "").strip()
                    desc = (item.findtext("description") or "").strip()
                    img_url = extract_media_from_xml_node(item)

                    link = ensure_english_pib_url(link)
                    prid = self.extract_prid_from_url(link) or deterministic_id("PIB", title)

                    releases.append({
                        "pib_id": prid,
                        "title": title,
                        "link": link,
                        "published_date": clean_date_string(pub_date),
                        "initial_desc": desc,
                        "image_url": img_url
                    })
        except Exception as e:
            # Fallback regex parser
            try:
                item_blocks = re.findall(r"<item>(.*?)</item>", raw_xml, flags=re.DOTALL | re.IGNORECASE)
                for it in item_blocks:
                    t_match = re.search(r"<title>(.*?)</title>", it, flags=re.DOTALL | re.IGNORECASE)
                    l_match = re.search(r"<link>(.*?)</link>", it, flags=re.DOTALL | re.IGNORECASE)
                    p_match = re.search(r"<pubDate>(.*?)</pubDate>", it, flags=re.DOTALL | re.IGNORECASE)
                    d_match = re.search(r"<description>(.*?)</description>", it, flags=re.DOTALL | re.IGNORECASE)
                    m_img = re.search(r'<(?:media:content|enclosure|media:thumbnail)[^>]+url=["\'](http[^"\']+)["\']', it, re.I)
                    img_url = m_img.group(1).strip() if m_img else ""

                    title = t_match.group(1).strip() if t_match else "Untitled"
                    link = l_match.group(1).strip() if l_match else ""
                    pub_date = p_match.group(1).strip() if p_match else ""
                    desc = d_match.group(1).strip() if d_match else ""

                    link = ensure_english_pib_url(link)
                    prid = self.extract_prid_from_url(link) or deterministic_id("PIB", title)
                    releases.append({
                        "pib_id": prid,
                        "title": title,
                        "link": link,
                        "published_date": clean_date_string(pub_date),
                        "initial_desc": desc,
                        "image_url": img_url
                    })
            except Exception as ex2:
                print(f"[Scraper] Error parsing RSS XML: {e} / {ex2}")

        return releases

    def fetch_article_full_content(self, url: str) -> Dict[str, str]:
        """
        Scrapes the full text, title, ministry, date, and authentic photograph from the PIB article URL.
        If the page is Hindi, automatically detects and follows the official 'English' link.
        """
        result = {
            "title": "",
            "ministry": "Government of India",
            "content": "",
            "date": "",
            "english_url": ensure_english_pib_url(url),
            "pib_id": self.extract_prid_from_url(url) or "",
            "image_url": ""
        }
        
        raw_html = self._make_request(url)
        if not raw_html:
            return result

        try:
            if THIRD_PARTY_SCRAPER_AVAILABLE:
                soup = BeautifulSoup(raw_html, "html.parser")

                # Check if this page has an English version switch link in language bar
                for a in soup.find_all("a"):
                    txt = re.sub(r"\s+", " ", a.get_text(" ", strip=True)).lower()
                    href = a.get("href", "")
                    if (txt == "english" or txt.startswith("english ")) and "prid=" in href.lower():
                        eng_url = href if href.startswith("http") else "https://pib.gov.in/" + href.lstrip("/")
                        eng_url = ensure_english_pib_url(eng_url)
                        eng_html = self._make_request(eng_url)
                        if eng_html:
                            raw_html = eng_html
                            soup = BeautifulSoup(raw_html, "html.parser")
                            result["english_url"] = eng_url
                            eng_prid = self.extract_prid_from_url(eng_url)
                            if eng_prid:
                                result["pib_id"] = eng_prid
                        break

                # Extract Real News Photograph
                active_page_url = result["english_url"] or url
                result["image_url"] = extract_media_from_soup(soup, active_page_url)

                # Extract Title (prefer official PIB #Titleh2 before generic h1/h2)
                title_elem = (
                    soup.find(id="Titleh2")
                    or soup.find("h1")
                    or soup.find("h2")
                    or soup.find(class_=re.compile(r"release-title|title", re.I))
                )
                if title_elem and len(title_elem.get_text(strip=True)) > 5:
                    result["title"] = title_elem.get_text(" ", strip=True)

                # Extract Ministry
                ministry_elem = soup.find(class_=re.compile(r"Ministry|minName|release-ministry", re.IGNORECASE))
                if ministry_elem:
                    result["ministry"] = ministry_elem.get_text(strip=True)

                # Extract Date
                date_elem = soup.find(class_=re.compile(r"ReleaseDate|release-date|date", re.IGNORECASE))
                if date_elem:
                    result["date"] = clean_date_string(date_elem.get_text(strip=True))

                # Extract Sub-heading if present
                h3_elem = soup.find("h3")
                subhead = h3_elem.get_text(strip=True) if h3_elem else ""

                # Extract Body Paragraphs (join tags cleanly with spaces)
                body_elem = soup.find("div", class_=re.compile(r"innertrans|release-text|content-area", re.IGNORECASE))
                if not body_elem:
                    body_elem = soup.find("article") or soup.find("main")

                if body_elem:
                    for unwanted in body_elem(["script", "style", "nav", "footer", "form"]):
                        unwanted.decompose()
                    paragraphs = [clean_paywall_and_whitespace(p.get_text(" ", strip=True)) for p in body_elem.find_all(["p", "li"])]
                    valid_p = [p for p in paragraphs if len(p) > 25]
                else:
                    paragraphs = [clean_paywall_and_whitespace(p.get_text(" ", strip=True)) for p in soup.find_all("p")]
                    valid_p = [p for p in paragraphs if len(p) > 30]

                if subhead and len(subhead) > 20:
                    valid_p.insert(0, clean_paywall_and_whitespace(subhead))

                result["content"] = "\n\n".join(valid_p)

                # Detect unresolved Hindi/regional-only PIB release so caller never saves garbled stubs
                t_check = result.get("title", "")
                c_check = result.get("content", "")
                t_dev = sum(1 for ch in t_check if "\u0900" <= ch <= "\u097f")
                c_dev = sum(1 for ch in c_check if "\u0900" <= ch <= "\u097f")
                c_alpha = sum(1 for ch in c_check if ch.isalpha() or ("\u0900" <= ch <= "\u097f"))
                if t_dev >= 3 or (c_alpha > 40 and (c_dev / c_alpha) > 0.30):
                    result["is_hindi_only"] = True
                    result["title"] = ""
                    result["content"] = ""

            else:
                # Built-in regex text extractor fallback
                text = re.sub(r"<(script|style|nav|footer)[^>]*>.*?</\1>", "", raw_html, flags=re.DOTALL | re.IGNORECASE)
                paragraphs = re.findall(r"<p[^>]*>(.*?)</p>", text, flags=re.DOTALL | re.IGNORECASE)
                clean_ps = []
                for p in paragraphs:
                    clean = re.sub(r"<[^>]+>", "", p).strip()
                    if len(clean) > 25:
                        clean_ps.append(clean)
                result["content"] = "\n\n".join(clean_ps)

        except Exception as e:
            print(f"[Scraper] Error parsing article HTML {url}: {e}")

        return result

    def get_new_releases(self) -> List[Dict]:
        """Pulls latest releases and fetches full text and media for each."""
        releases = self.fetch_latest_releases_from_rss()
        detailed_releases = []

        for item in releases:
            url = item["link"]
            details = self.fetch_article_full_content(url)
            content = details["content"] if details["content"] else item.get("initial_desc", "")
            img_url = details.get("image_url") or item.get("image_url", "")

            detailed_releases.append({
                "pib_id": details.get("pib_id") or item["pib_id"],
                "title": details.get("title") or item["title"],
                "ministry": details["ministry"],
                "link": details.get("english_url") or url,
                "published_date": details["date"] or item["published_date"],
                "content": content,
                "image_url": img_url
            })

        return detailed_releases

    def fetch_mann_ki_baat_episodes(self, limit: int = 3) -> List[Dict]:
        """Fetches the latest Mann Ki Baat episodes & transcripts from PM India with authentic photos & YouTube references."""
        episodes = []
        try:
            url = "https://www.pmindia.gov.in/en/mann-ki-baat/"
            html = self._make_request(url)
            if not html:
                return episodes

            soup = BeautifulSoup(html, "html.parser")
            found = 0
            for a in soup.find_all("a"):
                txt = a.get_text(strip=True)
                href = a.get("href", "")
                if ("episode" in txt.lower() or "mann ki baat" in txt.lower()) and "news_updates" in href:
                    full_link = href if href.startswith("http") else "https://www.pmindia.gov.in" + href
                    ep_id = deterministic_id("MKB", full_link)
                    
                    # Fetch episode full content & photograph
                    ep_html = self._make_request(full_link)
                    content = ""
                    ep_img = ""
                    ep_date = "Monthly Address"
                    yt_link = "https://www.youtube.com/results?search_query=mann+ki+baat+latest+episode"
                    if ep_html:
                        ep_soup = BeautifulSoup(ep_html, "html.parser")
                        ep_img = extract_media_from_soup(ep_soup, full_link)
                        ep_date = self._extract_html_date(ep_soup, "Monthly Address")
                        paras = [p.get_text(strip=True) for p in ep_soup.find_all("p") if len(p.get_text(strip=True)) > 40]
                        content = "\n\n".join(paras[:15])
                        for iframe in ep_soup.find_all("iframe"):
                            src = iframe.get("src", "")
                            if "youtube.com" in src or "youtu.be" in src:
                                yt_link = src
                                break

                    episodes.append({
                        "pib_id": ep_id,
                        "title": txt,
                        "ministry": "Prime Minister's Office (PMO)",
                        "link": full_link,
                        "youtube_link": yt_link,
                        "published_date": ep_date,
                        "content": content or txt,
                        "source_name": "Mann Ki Baat (PM Address)",
                        "image_url": ep_img
                    })
                    found += 1
                    if found >= limit:
                        break
        except Exception as e:
            print(f"[Scraper] Error fetching Mann Ki Baat: {e}")

        return episodes

    def fetch_pm_india_updates(self, limit: int = 4) -> List[Dict]:
        """Fetches PM visits, cabinet decisions, and bilateral summits with genuine event photographs."""
        updates = []
        try:
            url = "https://www.pmindia.gov.in/en/news-updates/"
            html = self._make_request(url)
            if not html:
                return updates

            soup = BeautifulSoup(html, "html.parser")
            seen_links = set()
            found = 0

            for a in soup.find_all("a"):
                href = a.get("href", "")
                txt = a.get_text(strip=True)
                if "/news_updates/" in href and len(txt) > 25 and href not in seen_links:
                    seen_links.add(href)
                    full_link = href if href.startswith("http") else "https://www.pmindia.gov.in" + href
                    clean_id = deterministic_id("PM", full_link)

                    # Quick fetch of article body & photograph
                    item_html = self._make_request(full_link)
                    content = ""
                    item_img = ""
                    item_date = "Official Release"
                    if item_html:
                        item_soup = BeautifulSoup(item_html, "html.parser")
                        item_img = extract_media_from_soup(item_soup, full_link)
                        item_date = self._extract_html_date(item_soup, "Official Release")
                        paras = [p.get_text(strip=True) for p in item_soup.find_all("p") if len(p.get_text(strip=True)) > 35]
                        content = "\n\n".join(paras[:10])

                    updates.append({
                        "pib_id": clean_id,
                        "title": txt,
                        "ministry": "Prime Minister's Office (PMO)",
                        "link": full_link,
                        "published_date": item_date,
                        "content": content or txt,
                        "source_name": "PM India (Visits & Cabinet)",
                        "image_url": item_img
                    })
                    found += 1
                    if found >= limit:
                        break
        except Exception as e:
            print(f"[Scraper] Error fetching PM India news updates: {e}")

        return updates

    def enrich_news_page(self, link: str, existing_img: str = "", existing_desc: str = "") -> Dict[str, str]:
        """Visits a newspaper/state news URL to extract og:image, JSON-LD body, and real article paragraphs (skipping navbar/newsletter blurbs)."""
        clean_desc = clean_paywall_and_whitespace(existing_desc)
        if any(pw in clean_desc.lower() for pw in PAYWALL_NOISE):
            clean_desc = ""
        img_out = existing_img or ""
        if img_out and any(b in img_out.lower() for b in GENERIC_IMG_BLACKLIST):
            img_out = ""

        if link and link.startswith("http") and THIRD_PARTY_SCRAPER_AVAILABLE:
            html_raw = self._make_request(link)
            if html_raw:
                try:
                    soup = BeautifulSoup(html_raw, "html.parser")
                    page_img = extract_media_from_soup(soup, link)
                    if page_img:
                        img_out = page_img

                    # Extract JSON-LD NewsArticle description / articleBody if embedded
                    ld_body = ""
                    ld_desc = ""
                    for sc in soup.find_all("script", type="application/ld+json"):
                        try:
                            import json as _json
                            obj = _json.loads(sc.get_text(strip=True) or "{}")
                            objs = obj if isinstance(obj, list) else [obj]
                            for entry in objs:
                                if not isinstance(entry, dict):
                                    continue
                                if entry.get("articleBody") and len(str(entry["articleBody"])) > len(ld_body):
                                    ld_body = clean_paywall_and_whitespace(str(entry["articleBody"]))
                                if entry.get("description") and len(str(entry["description"])) > len(ld_desc):
                                    ld_desc = clean_paywall_and_whitespace(str(entry["description"]))
                        except Exception:
                            continue

                    # Extract clean og:description / meta description
                    meta_desc = (
                        soup.find("meta", property="og:description")
                        or soup.find("meta", attrs={"name": "description"})
                    )
                    meta_text = clean_paywall_and_whitespace(meta_desc.get("content", "")) if meta_desc else ""
                    if any(pw in meta_text.lower() for pw in PAYWALL_NOISE):
                        meta_text = ""

                    # Target real article body container BEFORE falling back to <p> tags (excludes navbar/newsletter promos)
                    for chrome in soup(["script", "style", "nav", "header", "footer", "aside", "form"]):
                        chrome.decompose()
                    body_container = (
                        soup.find("div", id=re.compile(r"content-body", re.I))
                        or soup.find("div", class_=re.compile(r"articlebodycontent|story-details|pcl-full-text|story-content|article-text", re.I))
                        or soup.find(attrs={"itemprop": "articleBody"})
                        or soup.find("article")
                        or soup
                    )
                    paras = []
                    for p in body_container.find_all("p"):
                        txt = clean_paywall_and_whitespace(p.get_text(" ", strip=True))
                        t_low = txt.lower()
                        if len(txt) < 40:
                            continue
                        if any(pw in t_low for pw in PAYWALL_NOISE):
                            continue
                        if re.match(r"^(?:published|updated)\s*[-–:]\s*", t_low):
                            continue
                        paras.append(txt)
                    body_text = "\n\n".join(paras[:10])

                    best_lead = ld_desc or meta_text or clean_desc
                    if ld_body and len(ld_body) > len(body_text):
                        body_text = ld_body
                    if body_text and best_lead and best_lead[:60].lower() not in body_text.lower():
                        clean_desc = f"{best_lead}\n\n{body_text}".strip()
                    elif body_text:
                        clean_desc = body_text
                    elif best_lead:
                        clean_desc = best_lead
                except Exception as e:
                    print(f"[Scraper] Page enrich notice for {link}: {e}")

        return {"image_url": img_out, "content": clean_desc}

    def fetch_karnataka_news(self, limit: int = 10, skip_existing: bool = True) -> List[Dict]:
        """Fetches Karnataka state specific government policies, acts, and developments with authentic photos."""
        karnataka_items = []
        feed_url = "https://www.thehindu.com/news/national/karnataka/feeder/default.rss"
        try:
            raw_xml = self._make_request(feed_url)
            if raw_xml:
                import xml.etree.ElementTree as ET
                root = ET.fromstring(raw_xml)
                channel = root.find("channel")
                if channel is not None:
                    count = 0
                    scanned = 0
                    for item in channel.findall("item"):
                        if scanned >= limit * 4:
                            break
                        scanned += 1
                        title = (item.findtext("title") or "Untitled").strip()
                        link = (item.findtext("link") or "").strip()
                        pub_date = (item.findtext("pubDate") or "").strip()
                        desc = (item.findtext("description") or "").strip()
                        clean_desc = re.sub(r"<[^>]+>", "", desc).strip()
                        item_id = deterministic_id("KAR", link or title)
                        if skip_existing:
                            try:
                                import database as _db
                                if _db.is_article_duplicate(item_id, link, title):
                                    continue
                            except Exception:
                                pass
                        rss_img = extract_media_from_xml_node(item)
                        enriched = self.enrich_news_page(link, rss_img, clean_desc)

                        karnataka_items.append({
                            "pib_id": item_id,
                            "title": title,
                            "ministry": "Government of Karnataka",
                            "link": link,
                            "published_date": clean_date_string(pub_date),
                            "content": enriched["content"] or title,
                            "source_name": "Karnataka State News",
                            "image_url": enriched["image_url"]
                        })
                        count += 1
                        if count >= limit:
                            break
        except Exception as e:
            print(f"[Scraper] Error fetching Karnataka news: {e}")

        return karnataka_items

    def fetch_reputed_newspapers(self, limit: int = 24, skip_existing: bool = True) -> List[Dict]:
        """Fetches national, editorial, explained, and sci-tech news from The Hindu and Indian Express RSS feeds."""
        newspaper_items = []
        feeds = [
            ("The Hindu", "https://www.thehindu.com/news/national/feeder/default.rss"),
            ("Indian Express", "https://indianexpress.com/section/india/feed/"),
            ("The Hindu Editorial", "https://www.thehindu.com/opinion/editorial/feeder/default.rss"),
            ("The Hindu Sci-Tech", "https://www.thehindu.com/sci-tech/science/feeder/default.rss"),
            ("Indian Express Explained", "https://indianexpress.com/section/explained/feed/"),
        ]

        per_feed = max(4, limit // len(feeds))
        for source_label, feed_url in feeds:
            try:
                raw_xml = self._make_request(feed_url)
                if not raw_xml:
                    continue

                import xml.etree.ElementTree as ET
                root = ET.fromstring(raw_xml)
                channel = root.find("channel")
                if channel is None:
                    continue

                count = 0
                scanned = 0
                for item in channel.findall("item"):
                    if scanned >= per_feed * 4:
                        break
                    scanned += 1
                    title = (item.findtext("title") or "Untitled").strip()
                    link = (item.findtext("link") or "").strip()
                    pub_date = (item.findtext("pubDate") or "").strip()
                    desc = (item.findtext("description") or "").strip()
                    clean_desc = re.sub(r"<[^>]+>", "", desc).strip()
                    item_id = deterministic_id("NEWS", link or title)
                    if skip_existing:
                        try:
                            import database as _db
                            if _db.is_article_duplicate(item_id, link, title):
                                continue
                        except Exception:
                            pass
                    rss_img = extract_media_from_xml_node(item)
                    enriched = self.enrich_news_page(link, rss_img, clean_desc)

                    newspaper_items.append({
                        "pib_id": item_id,
                        "title": title,
                        "ministry": f"National Press ({source_label})",
                        "link": link,
                        "published_date": clean_date_string(pub_date),
                        "content": enriched["content"] or title,
                        "source_name": source_label,
                        "image_url": enriched["image_url"]
                    })
                    count += 1
                    if count >= per_feed:
                        break

            except Exception as e:
                print(f"[Scraper] Error fetching {source_label}: {e}")

        return newspaper_items

if __name__ == "__main__":
    scraper = PIBScraper()
    print("[Scraper] Checking for releases...")
    items = scraper.fetch_latest_releases_from_rss()
    print(f"[Scraper] Retrieved {len(items)} releases from RSS.")
    if items:
        sample = items[0]
        print(f"Sample: {sample['title']} (PRID: {sample['pib_id']}) -> {sample['link']}")
