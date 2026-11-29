"""Unified CLI entrypoint for AI Executive Assistant (AIEA) OS Starter."""

import argparse
import os
import sys

CORE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(CORE_DIR, "..", ".."))
if CORE_DIR not in sys.path:
    sys.path.insert(0, CORE_DIR)

from git_sync_engine import get_git_status, sync_repository  # noqa: E402
from integrity_doctor_engine import run_doctor  # noqa: E402
from module_manager import list_modules, set_module_state  # noqa: E402
from sync_engine import push_markdown_to_drive  # noqa: E402
from traffic_light_gate import load_telemetry, log_flag, resolve_flag  # noqa: E402


def main() -> int:
    """Dispatch AIEA OS CLI subcommands."""
    parser = argparse.ArgumentParser(description="AI Executive Assistant (AIEA) OS Master CLI")
    sub = parser.add_subparsers(dest="domain", required=True)

    # ops
    ops_p = sub.add_parser("ops", help="System diagnostics and session closeout")
    ops_sub = ops_p.add_subparsers(dest="action", required=True)
    ops_sub.add_parser("doctor", help="Run cross-system integrity doctor")
    close_p = ops_sub.add_parser("close-session", help="Commit and push repository changes")
    close_p.add_argument("--dry-run", action="store_true", help="Inspect git status without committing")
    close_p.add_argument("--commit-message", default="", help="Optional custom git commit message")
    close_p.add_argument("--no-push", action="store_true", help="Commit locally without pushing")

    # telemetry
    tel_p = sub.add_parser("telemetry", help="Workspace RED/YELLOW/GREEN traffic light telemetry")
    tel_sub = tel_p.add_subparsers(dest="action", required=True)
    status_p = tel_sub.add_parser("status", help="Show active telemetry flags")
    status_p.add_argument("--all", action="store_true", help="Show all workspaces")
    log_p = tel_sub.add_parser("log", help="Log a YELLOW or RED flag")
    log_p.add_argument("--workspace", required=True)
    log_p.add_argument("--level", required=True, choices=["RED", "YELLOW"])
    log_p.add_argument("--summary", required=True)
    res_p = tel_sub.add_parser("resolve", help="Resolve an active flag")
    res_p.add_argument("--workspace", required=True)
    res_p.add_argument("--id", required=True)

    # vault
    vault_p = sub.add_parser("vault", help="Optional Google Workspace document sync")
    vault_sub = vault_p.add_subparsers(dest="action", required=True)
    push_p = vault_sub.add_parser("push", help="Push a Markdown file to Google Docs when enabled")
    push_p.add_argument("--file", required=True)
    push_p.add_argument("--folder-id", default=None)

    # modules
    mod_p = sub.add_parser("modules", help="List, add, or remove optional AIEA OS modules")
    mod_sub = mod_p.add_subparsers(dest="action", required=True)
    mod_sub.add_parser("list", help="Show installed and optional modules")
    mod_add = mod_sub.add_parser("add", help="Enable an optional module")
    mod_add.add_argument("name", help="Module key from 'modules list'")
    mod_rem = mod_sub.add_parser("remove", help="Disable an optional module")
    mod_rem.add_argument("name", help="Module key from 'modules list'")

    args = parser.parse_args()

    if args.domain == "ops":
        if args.action == "doctor":
            return 0 if run_doctor(ROOT_DIR) else 1
        if args.action == "close-session":
            st = get_git_status(ROOT_DIR)
            if args.dry_run:
                print(f"[DRY RUN] dirty_count={st['dirty_count']} files={st['files']}")
                return 0
            res = sync_repository(ROOT_DIR, commit_message=args.commit_message, push=not args.no_push)
            print(res["message"])
            return 0 if res["success"] else 1

    if args.domain == "telemetry":
        if args.action == "status":
            data = load_telemetry(ROOT_DIR)
            print(f"Active flags: {len(data.get('flags', []))} | Resolved: {len(data.get('resolved', []))}")
            for item in data.get("flags", []):
                print(f"  - [{item['level']}] {item['id']} ({item['workspace']}): {item['summary']}")
            return 0
        if args.action == "log":
            entry = log_flag(ROOT_DIR, args.workspace, args.level, args.summary)
            print(f"[LOGGED] {entry['id']} ({entry['level']}) in {entry['workspace']}")
            return 0
        if args.action == "resolve":
            ok = resolve_flag(ROOT_DIR, args.workspace, args.id)
            print("[RESOLVED]" if ok else "[NOT FOUND]")
            return 0 if ok else 1

    if args.domain == "vault" and args.action == "push":
        return push_markdown_to_drive(args.file, folder_id=args.folder_id)

    if args.domain == "modules":
        if args.action == "list":
            print("\nAIEA OS Modules:")
            for item in list_modules(ROOT_DIR):
                mark = "ON " if item["enabled"] else "OFF"
                print(f"  [{mark}] {item['name']}: {item['label']} ({item['description']})")
            print("")
            return 0
        try:
            if args.action == "add":
                set_module_state(ROOT_DIR, args.name, True)
                print(f"[ENABLED] Module '{args.name}' added and .agents/AGENTS.md refreshed.")
                return 0
            if args.action == "remove":
                set_module_state(ROOT_DIR, args.name, False)
                print(f"[DISABLED] Module '{args.name}' removed and .agents/AGENTS.md refreshed.")
                return 0
        except ValueError as exc:
            print(f"[ERROR] {exc}")
            return 1

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
