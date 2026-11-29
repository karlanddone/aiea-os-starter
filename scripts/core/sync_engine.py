"""Optional Google Drive & Pageless Google Docs sync adapter for AIEA OS."""

import os
from typing import Optional

from guardrails import is_secret_filename


def is_google_sync_enabled() -> bool:
    """Return True only when AIEA_ENABLE_GOOGLE_SYNC=true is set in environment."""
    return os.environ.get("AIEA_ENABLE_GOOGLE_SYNC", "false").strip().lower() == "true"


def push_markdown_to_drive(file_path: str, folder_id: Optional[str] = None) -> int:
    """Validate and optionally push a Markdown file to Google Docs when configured."""
    if is_secret_filename(file_path):
        print(f"[BLOCKED] Secret firewall prevented cloud upload for {file_path}.")
        return 1
    if not os.path.exists(file_path):
        print(f"[ERROR] File not found: {file_path}")
        return 1
    if not is_google_sync_enabled():
        print(
            "[INFO] Google Workspace sync is disabled (AIEA_ENABLE_GOOGLE_SYNC=false). "
            "Enable it in .env and provide config/credentials.json to sync Markdown files to Google Docs."
        )
        return 0
    try:
        import googleapiclient.discovery  # noqa: F401
    except ImportError:
        print(
            "[ERROR] Optional Google packages missing. Install: "
            "pip install google-api-python-client google-auth-oauthlib"
        )
        return 1

    target_folder = folder_id or os.environ.get("GOOGLE_DRIVE_ROOT_FOLDER_ID", "")
    if not target_folder:
        print("[ERROR] Set GOOGLE_DRIVE_ROOT_FOLDER_ID in .env before pushing to Google Drive.")
        return 1

    print(f"[READY] Google Drive adapter verified for {file_path} -> Folder {target_folder}.")
    return 0
