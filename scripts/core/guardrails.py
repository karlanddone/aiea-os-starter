"""Security and privacy guardrails for AI Executive Assistant (AIEA) OS."""

import os
import re
from typing import List, Tuple

SECRET_FILENAME_PATTERNS = (
    "token",
    "secret",
    "credentials.json",
    "passkey",
    ".pem",
    ".key",
    ".env",
)

SECRET_CONTENT_PATTERNS: List[Tuple[str, str]] = [
    ("GitHub Token", r"\bgh[pousr]_[A-Za-z0-9]{20,}"),
    ("Google API Key", r"\bAIza[0-9A-Za-z\-_]{30,}"),
    ("OAuth Refresh/Access Token", r"\bya29\.[0-9A-Za-z\-_]{20,}"),
    ("Private Key Header", r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    ("OpenAI / Anthropic Style Key", r"\bsk-(?:proj-|ant-)?[A-Za-z0-9\-_]{20,}"),
]

BLOCKED_EMAIL_METHODS = (
    "users().messages().send",
    "users().drafts().send",
)


def is_secret_filename(path: str) -> bool:
    """Return True when a path looks like credentials, tokens, or local-only keys."""
    norm = path.replace("\\", "/").lower()
    base = os.path.basename(norm)
    if base.endswith(".template.json") or base.endswith(".example"):
        return False
    if "00 - local only & passkeys" in norm:
        return True
    return any(pat in base for pat in SECRET_FILENAME_PATTERNS)


def scan_text_for_secrets(text: str) -> List[str]:
    """Return a list of matching secret labels found in text."""
    hits: List[str] = []
    for label, pattern in SECRET_CONTENT_PATTERNS:
        if re.search(pattern, text):
            hits.append(label)
    return hits


def scan_directory_for_secrets(root_dir: str) -> List[Tuple[str, str]]:
    """Scan non-git, non-cache text files inside root_dir for secret signatures."""
    findings: List[Tuple[str, str]] = []
    skip_dirs = {".git", "__pycache__", ".venv", "venv", "node_modules"}
    text_exts = {".md", ".py", ".json", ".txt", ".yml", ".yaml", ".toml"}
    for current_root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for fname in files:
            fpath = os.path.join(current_root, fname)
            rel = os.path.relpath(fpath, root_dir)
            if fname.endswith((".template.json", ".example")):
                continue
            ext = os.path.splitext(fname)[1].lower()
            if ext not in text_exts:
                continue
            try:
                with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
            except OSError:
                continue
            for label in scan_text_for_secrets(content):
                findings.append((rel, label))
    return findings
