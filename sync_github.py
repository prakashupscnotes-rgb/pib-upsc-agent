import os
import base64
import json
import urllib.request
import urllib.error
from typing import Dict
from pathlib import Path
import config

REPO_OWNER = "prakashupscnotes-rgb"
REPO_NAME = "pib-upsc-agent"
BRANCH = "main"

FILES_TO_SYNC = [
    "streamlit_app.py",
    "web_app.py",
    "thematic_assets.py",
    "wildlife_habitat.py",
    "defence_space_catalog.py",
    "media_verifier.py",
    "interactive_map.py",
    "geography_atlas.py",
    "portal_content.py",
    "vajiram_content.py",
    "agent.py",
    "scraper.py",
    "database.py",
    "telegram_notifier.py",
    "main.py",
    "config.py",
    "sync_github.py",
    "requirements.txt",
    "README.md",
    ".env.example",
    ".gitignore",
    ".streamlit/config.toml",
    "logo.png",
    "static/videos/You_To_UPSC_no_emblem.mp4",
    "static/videos/You_To_UPSC_vertical.mp4",
    "pib_upsc.db"
]

def get_github_token() -> str:
    """Gets token from environment, Streamlit secrets, or local .env."""
    token = config._get_secret("GITHUB_TOKEN", "")
    if token:
        return token
    env_file = Path(__file__).resolve().parent / ".env"
    if env_file.exists():
        with open(env_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("GITHUB_TOKEN=") and len(line.split("=", 1)[1]) > 5:
                    return line.split("=", 1)[1].strip()
    return ""

def get_file_sha(file_path: str, token: str) -> str:
    """Fetches the current SHA of a file on GitHub if it exists."""
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/contents/{file_path}?ref={BRANCH}"
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "PIB-UPSC-AutoSync"
    }
    if token:
        headers["Authorization"] = f"token {token}"
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("sha", "")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return ""
        raise e

def push_file_to_github(file_path: str, token: str) -> bool:
    """Uploads/updates a local file directly to GitHub via API."""
    local_p = Path(__file__).resolve().parent / file_path
    if not local_p.exists():
        return False

    with open(local_p, "rb") as f:
        content_bytes = f.read()

    b64_content = base64.b64encode(content_bytes).decode("utf-8")
    sha = get_file_sha(file_path, token)

    payload = {
        "message": f"Auto-sync {file_path} from local workspace",
        "content": b64_content,
        "branch": BRANCH
    }
    if sha:
        payload["sha"] = sha

    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/contents/{file_path}"
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
        "Content-Type": "application/json",
        "User-Agent": "PIB-UPSC-AutoSync"
    }

    try:
        req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="PUT")
        with urllib.request.urlopen(req) as resp:
            return resp.status in (200, 201)
    except Exception as e:
        print(f"[AutoSync] Error syncing {file_path}: {e}")
        return False

def sync_all_files(token: str = None) -> Dict[str, bool]:
    """Syncs all critical project files to GitHub."""
    tok = token or get_github_token()
    if not tok:
        print("[AutoSync] No GITHUB_TOKEN configured. Please set GITHUB_TOKEN in your .env file.")
        return {}

    results = {}
    print(f"[AutoSync] Starting automatic sync to https://github.com/{REPO_OWNER}/{REPO_NAME}...")
    for f in FILES_TO_SYNC:
        success = push_file_to_github(f, tok)
        results[f] = success
        status = "OK" if success else "FAILED"
        print(f" -> {f}: {status}")

    return results

if __name__ == "__main__":
    import sys
    token = sys.argv[1] if len(sys.argv) > 1 else None
    sync_all_files(token)
