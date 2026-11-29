"""Git repository status and session closeout sync engine for AIEA OS."""

import os
import subprocess
from datetime import datetime
from typing import Dict


def get_git_status(repo_dir: str) -> Dict:
    """Inspect local git status cleanly without modifying files."""
    if not os.path.exists(os.path.join(repo_dir, ".git")):
        return {"is_git": False, "dirty_count": 0, "files": []}
    res = subprocess.run(
        ["git", "-C", repo_dir, "status", "--porcelain"],
        capture_output=True,
        text=True,
        check=False,
    )
    lines = [line for line in res.stdout.splitlines() if line.strip()]
    return {"is_git": True, "dirty_count": len(lines), "files": lines}


def sync_repository(repo_dir: str, commit_message: str = "", push: bool = True) -> Dict:
    """Stage, commit, and optionally push local repository changes."""
    status = get_git_status(repo_dir)
    if not status["is_git"]:
        return {"success": False, "message": "Directory is not a Git repository."}
    if status["dirty_count"] == 0:
        return {"success": True, "message": "Working tree clean; nothing to commit."}

    msg = commit_message.strip() or f"chore(ops): AIEA session sync [{datetime.now().strftime('%Y-%m-%d %H:%M')}]"
    subprocess.run(["git", "-C", repo_dir, "add", "."], check=True)
    subprocess.run(["git", "-C", repo_dir, "commit", "-m", msg], check=True)
    if push:
        has_remote = subprocess.run(
            ["git", "-C", repo_dir, "remote"],
            capture_output=True,
            text=True,
            check=False,
        )
        if has_remote.stdout.strip():
            subprocess.run(["git", "-C", repo_dir, "push"], check=True)
            return {"success": True, "message": f"Committed and pushed: {msg}"}
    return {"success": True, "message": f"Committed locally: {msg}"}
