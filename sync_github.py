import base64
import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional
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
    "agent.py",
    "scraper.py",
    "database.py",
    "telegram_notifier.py",
    "main.py",
    "config.py",
    "create_bundle.py",
    "sync_github.py",
    "requirements.txt",
    "render.yaml",
    "README.md",
    ".env.example",
    ".gitignore",
    ".streamlit/config.toml",
    ".github/workflows/monitor.yml",
    "tests/test_app_suite.py",
    "logo.png",
    "static/manifest.webmanifest",
    "static/icons/apple-touch-icon.png",
    "static/icons/apple-touch-icon-152.png",
    "static/icons/favicon-32.png",
    "static/icons/icon-192.png",
    "static/icons/icon-512.png",
    "static/icons/icon-maskable-512.png",
    "static/videos/You_To_UPSC_no_emblem.mp4",
    "static/videos/You_To_UPSC_vertical.mp4",
    "pib_upsc.db",
]


def get_files_to_sync(base_dir: Optional[Path] = None) -> List[str]:
    """Returns deduplicated relative POSIX paths for code, tests, static assets, and database."""
    root = base_dir or Path(__file__).resolve().parent
    ordered: List[str] = []
    seen = set()

    def _add(rel_path: str):
        norm = rel_path.replace("\\", "/")
        if norm not in seen and (root / norm).is_file():
            seen.add(norm)
            ordered.append(norm)

    for rel in FILES_TO_SYNC:
        _add(rel)

    for folder in ("static", "tests"):
        fdir = root / folder
        if not fdir.exists():
            continue
        for p in sorted(fdir.rglob("*")):
            if not p.is_file():
                continue
            if "__pycache__" in p.parts or p.suffix in (".pyc", ".pyo"):
                continue
            _add(p.relative_to(root).as_posix())

    return ordered


def get_github_token() -> str:
    """Gets GitHub token from environment variables, Streamlit secrets, or local .env."""
    for key in ("GITHUB_TOKEN", "GH_TOKEN"):
        token = config._get_secret(key, "")
        if token:
            return token
    env_file = Path(__file__).resolve().parent / ".env"
    if env_file.exists():
        with open(env_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                for prefix in ("GITHUB_TOKEN=", "GH_TOKEN="):
                    if line.startswith(prefix) and len(line.split("=", 1)[1].strip()) > 5:
                        return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def _gh_request(method: str, path: str, token: str, payload: Optional[dict] = None) -> dict:
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/{path.lstrip('/')}"
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "PIB-UPSC-AutoSync",
    }
    if token:
        headers["Authorization"] = f"token {token}"
    data_bytes = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data_bytes = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data_bytes, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=45) as resp:
        raw = resp.read().decode("utf-8")
        return json.loads(raw) if raw else {}


def get_file_sha(file_path: str, token: str) -> str:
    """Fetches the current SHA of a file on GitHub if it exists."""
    try:
        data = _gh_request("GET", f"contents/{file_path}?ref={BRANCH}", token)
        return data.get("sha", "")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return ""
        raise e


def push_file_to_github(file_path: str, token: str, message: Optional[str] = None) -> bool:
    """Uploads/updates a single local file directly to GitHub via Contents API."""
    local_p = Path(__file__).resolve().parent / file_path
    if not local_p.exists():
        return False

    content_bytes = local_p.read_bytes()
    b64_content = base64.b64encode(content_bytes).decode("utf-8")
    sha = get_file_sha(file_path, token)

    payload = {
        "message": message or f"Auto-sync {file_path} from local workspace",
        "content": b64_content,
        "branch": BRANCH,
    }
    if sha:
        payload["sha"] = sha

    try:
        _gh_request("PUT", f"contents/{file_path}", token, payload)
        return True
    except Exception as e:
        print(f"[AutoSync] Error syncing {file_path}: {e}")
        return False


def sync_all_atomic(
    token: str,
    commit_message: str = "Sync updated UPSC & PIB dashboard, PWA icons, tests, and database",
) -> Dict[str, bool]:
    """Uploads all project files in a single atomic commit on GitHub via the Git Data API."""
    root = Path(__file__).resolve().parent
    files = get_files_to_sync(root)
    ref_data = _gh_request("GET", f"git/ref/heads/{BRANCH}", token)
    parent_commit_sha = ref_data["object"]["sha"]
    parent_commit = _gh_request("GET", f"git/commits/{parent_commit_sha}", token)
    base_tree_sha = parent_commit["tree"]["sha"]

    tree_entries = []
    results: Dict[str, bool] = {}
    for rel in files:
        content_b64 = base64.b64encode((root / rel).read_bytes()).decode("utf-8")
        blob = _gh_request("POST", "git/blobs", token, {"content": content_b64, "encoding": "base64"})
        tree_entries.append({
            "path": rel,
            "mode": "100644",
            "type": "blob",
            "sha": blob["sha"],
        })
        results[rel] = True

    new_tree = _gh_request("POST", "git/trees", token, {"base_tree": base_tree_sha, "tree": tree_entries})
    new_commit = _gh_request(
        "POST",
        "git/commits",
        token,
        {"message": commit_message, "tree": new_tree["sha"], "parents": [parent_commit_sha]},
    )
    _gh_request("PATCH", f"git/refs/heads/{BRANCH}", token, {"sha": new_commit["sha"], "force": False})
    print(f"[AutoSync] Atomic commit {new_commit['sha'][:7]} pushed ({len(tree_entries)} files) to {REPO_OWNER}/{REPO_NAME}@{BRANCH}")
    return results


def sync_all_files(token: str = None, atomic: bool = True) -> Dict[str, bool]:
    """Syncs all critical project files, tests, and static assets to GitHub."""
    tok = token or get_github_token()
    if not tok:
        print("[AutoSync] No GITHUB_TOKEN configured. Set GITHUB_TOKEN in environment or .env.")
        return {}

    print(f"[AutoSync] Starting sync to https://github.com/{REPO_OWNER}/{REPO_NAME} ({BRANCH})...")
    if atomic:
        try:
            return sync_all_atomic(tok)
        except Exception as e:
            print(f"[AutoSync] Atomic commit failed ({e}); falling back to per-file sync...")

    results = {}
    for f in get_files_to_sync():
        success = push_file_to_github(f, tok)
        results[f] = success
        print(f" -> {f}: {'OK' if success else 'FAILED'}")
    return results


def trigger_render_deploy(deploy_hook_url: Optional[str] = None) -> bool:
    """Triggers a Render deploy hook if RENDER_DEPLOY_HOOK is configured."""
    hook = (deploy_hook_url or config._get_secret("RENDER_DEPLOY_HOOK", "")).strip()
    if not hook:
        return False
    req = urllib.request.Request(hook, data=b"", method="POST", headers={"User-Agent": "PIB-UPSC-AutoDeploy"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return 200 <= resp.status < 300


if __name__ == "__main__":
    import sys

    tok_arg = sys.argv[1] if len(sys.argv) > 1 else None
    sync_all_files(tok_arg)
    if config._get_secret("RENDER_DEPLOY_HOOK", ""):
        ok = trigger_render_deploy()
        print("[Deploy] Render deploy hook triggered:", ok)
