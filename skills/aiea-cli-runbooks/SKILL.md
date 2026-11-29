---
name: aiea-cli-runbooks
description: Read before executing AIEA OS CLI commands via scripts/core/aiea_cli.py (ops doctor, telemetry status/log/resolve, git sync, or optional Drive sync).
---

# AIEA OS CLI Runbooks

Always run commands from your AIEA repository root:

## 1. Integrity Doctor (`ops doctor`)
```bash
python scripts/core/aiea_cli.py ops doctor
```
Verifies rule byte ceilings (`GEMINI.md <= 12,000 B`, `AGENTS.md <= 6,000 B`), workspace path resolution, local index link health, `.gitignore` secret hygiene, and zero tracked credential files.

## 2. Add or Remove Modular Infrastructure (`modules`)
```bash
python scripts/core/aiea_cli.py modules list
python scripts/core/aiea_cli.py modules add cloud_sync
python scripts/core/aiea_cli.py modules remove traffic_light_telemetry
```

## 3. Traffic Light Telemetry (`telemetry`)
```bash
python scripts/core/aiea_cli.py telemetry status --all
python scripts/core/aiea_cli.py telemetry log --workspace "HQ" --level YELLOW --summary "Short blocker summary"
python scripts/core/aiea_cli.py telemetry resolve --workspace "HQ" --id YEL-001
```

## 3. Git Sync & Closeout (`ops close-session`)
```bash
python scripts/core/aiea_cli.py ops close-session --dry-run
python scripts/core/aiea_cli.py ops close-session --commit-message "chore(ops): session closeout"
```

## 4. Optional Google Drive Markdown Push
Only available when `AIEA_ENABLE_GOOGLE_SYNC="true"` and local Google OAuth packages (`google-api-python-client`, `google-auth-oauthlib`) plus `config/credentials.json` are configured:
```bash
python scripts/core/aiea_cli.py vault push --file "vault/1 - Projects/sample.md"
```
