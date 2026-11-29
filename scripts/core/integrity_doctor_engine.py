"""7-Gate cross-system integrity doctor for AIEA OS Starter."""

import importlib.util
import json
import os
import py_compile
import re
import subprocess
from typing import List, Tuple

from guardrails import is_secret_filename, scan_directory_for_secrets
from module_manager import AVAILABLE_MODULES


def _check_rule_ceilings(root_dir: str) -> Tuple[bool, str]:
    gemini_path = os.path.join(root_dir, "GEMINI.md")
    agents_path = os.path.join(root_dir, ".agents", "AGENTS.md")
    issues: List[str] = []
    if os.path.exists(gemini_path):
        size = os.path.getsize(gemini_path)
        if size > 12000:
            issues.append(f"GEMINI.md is {size} B (cap 12,000 B)")
    if os.path.exists(agents_path):
        size = os.path.getsize(agents_path)
        if size > 6000:
            issues.append(f".agents/AGENTS.md is {size} B (cap 6,000 B)")
    return (len(issues) == 0, "; ".join(issues) or "within byte caps")


def _check_workspace_paths(root_dir: str) -> Tuple[bool, str]:
    cfg_path = os.path.join(root_dir, "config", "workspace_paths.py")
    if not os.path.exists(cfg_path):
        return True, "template mode (run setup_aiea.py to generate config/workspace_paths.py)"
    spec = importlib.util.spec_from_file_location("workspace_paths", cfg_path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    spheres = getattr(mod, "SPHERE_PATHS", {})
    missing = [k for k, v in spheres.items() if not os.path.exists(v)]
    if missing:
        return False, f"missing sphere path(s): {', '.join(missing)}"
    return True, f"{len(spheres)} sphere path(s) resolved"


def _check_markdown_links(root_dir: str) -> Tuple[bool, str]:
    broken: List[str] = []
    pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    skip_dirs = {".git", "__pycache__", ".venv", "venv", "node_modules", "templates"}
    for current_root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for fname in files:
            if not fname.endswith(".md"):
                continue
            fpath = os.path.join(current_root, fname)
            with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()
            for target in pattern.findall(text):
                clean = target.split("#", 1)[0].strip()
                if not clean or clean.startswith(("http://", "https://", "file://", "mailto:")):
                    continue
                if "{{" in clean:
                    continue
                resolved = os.path.normpath(os.path.join(current_root, clean))
                if not os.path.exists(resolved):
                    broken.append(f"{os.path.relpath(fpath, root_dir)} -> {clean}")
    if broken:
        return False, f"{len(broken)} broken link(s): {broken[0]}"
    return True, "0 broken relative markdown links"


def _check_git_secrets(root_dir: str) -> Tuple[bool, str]:
    content_hits = scan_directory_for_secrets(root_dir)
    if content_hits:
        return False, f"secret signature in {content_hits[0][0]} ({content_hits[0][1]})"

    if os.path.exists(os.path.join(root_dir, ".git")):
        res = subprocess.run(
            ["git", "-C", root_dir, "ls-files"],
            capture_output=True,
            text=True,
            check=False,
        )
        tracked_secrets = [line for line in res.stdout.splitlines() if is_secret_filename(line)]
        if tracked_secrets:
            return False, f"tracked secret file: {tracked_secrets[0]}"
    return True, "0 tracked secrets or token signatures"


def _check_python_syntax(root_dir: str) -> Tuple[bool, str]:
    checked = 0
    for current_root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if d not in {".git", "__pycache__", ".venv", "venv"}]
        for fname in files:
            if not fname.endswith(".py"):
                continue
            fpath = os.path.join(current_root, fname)
            py_compile.compile(fpath, doraise=True)
            checked += 1
    return True, f"compiled {checked} Python file(s) cleanly"


def _check_manifest(root_dir: str) -> Tuple[bool, str]:
    mp = os.path.join(root_dir, "config", "aiea_manifest.json")
    if not os.path.exists(mp):
        return True, "template mode (run setup_aiea.py to generate config/aiea_manifest.json)"
    try:
        data = json.loads(open(mp, "r", encoding="utf-8").read())
    except Exception as exc:
        return False, f"invalid aiea_manifest.json: {exc}"
    mods = data.get("modules", {})
    unknown = [k for k in mods if k not in AVAILABLE_MODULES]
    if unknown:
        return False, f"unknown module key(s) in manifest: {', '.join(unknown)}"
    enabled_cnt = sum(1 for v in mods.values() if v)
    return True, f"preset={data.get('preset', 'custom')} ({enabled_cnt} module(s) enabled)"


def run_doctor(root_dir: str) -> bool:
    """Run all AIEA integrity gates and return True when every gate passes."""
    gates = [
        ("1. Rule Byte Ceilings", _check_rule_ceilings(root_dir)),
        ("2. Workspace Sphere Resolution", _check_workspace_paths(root_dir)),
        ("3. Relative Markdown Link Audit", _check_markdown_links(root_dir)),
        ("4. Secret & Git Hygiene Firewall", _check_git_secrets(root_dir)),
        ("5. Python Syntax Verification", _check_python_syntax(root_dir)),
        ("6. Modular Manifest Parity", _check_manifest(root_dir)),
    ]
    print("\n=======================================================")
    print(" AIEA OS: CROSS-SYSTEM INTEGRITY DOCTOR")
    print("=======================================================")
    all_pass = True
    for label, (ok, detail) in gates:
        tag = "[PASS]" if ok else "[FAIL]"
        if not ok:
            all_pass = False
        print(f" {tag} {label} ({detail})")
    print("=======================================================")
    print(" OVERALL STATUS:", "ALL GATES GREEN" if all_pass else "ACTION REQUIRED")
    print("=======================================================\n")
    return all_pass
