"""Interactive Needs Questionnaire & Bootstrap Wizard for AI Executive Assistant (AIEA) OS."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List

STARTER_ROOT = Path(__file__).resolve().parent
CORE_DIR = STARTER_ROOT / "scripts" / "core"
if str(CORE_DIR) not in sys.path:
    sys.path.insert(0, str(CORE_DIR))

from module_manager import (  # noqa: E402
    AVAILABLE_MODULES,
    PRESETS,
    regenerate_agents_overlay,
    save_manifest,
)


def _render_template(template_path: Path, replacements: Dict[str, str]) -> str:
    text = template_path.read_text(encoding="utf-8")
    for key, val in replacements.items():
        text = text.replace(f"{{{{{key}}}}}", val)
    return text


def bootstrap_workspace(
    target_root: Path,
    user_name: str,
    org_name: str,
    assistant_name: str,
    workspace_name: str,
    modules: Dict[str, bool],
    preset: str = "standard",
    ide_targets: List[str] | None = None,
    spheres: List[str] | None = None,
    install_global_gemini: bool = False,
) -> None:
    """Populate personalized rules, multi-IDE entrypoints, manifest, and PARA vault."""
    ide_list = ide_targets or ["antigravity", "claude_code", "codex_cursor_windsurf"]
    sphere_list = spheres or [workspace_name]
    if workspace_name not in sphere_list:
        sphere_list.insert(0, workspace_name)

    replacements = {
        "USER_NAME": user_name,
        "ORG_NAME": org_name,
        "ASSISTANT_NAME": assistant_name,
        "WORKSPACE_NAME": workspace_name,
        "ROOT_DIR": str(target_root),
    }

    templates_dir = STARTER_ROOT / "templates"
    gemini_text = _render_template(templates_dir / "GEMINI.template.md", replacements)
    (target_root / "GEMINI.md").write_text(gemini_text, encoding="utf-8")

    if install_global_gemini:
        global_dir = Path.home() / ".gemini"
        global_dir.mkdir(parents=True, exist_ok=True)
        (global_dir / "GEMINI.md").write_text(gemini_text, encoding="utf-8")

    # Root IDE-agnostic entrypoints (Claude Code, Codex, Cursor, Windsurf, etc.)
    pointer_body = (
        f"# AI Executive Assistant (AIEA) OS Entrypoint ({assistant_name})\n\n"
        f"Before acting in **{workspace_name}**, read:\n"
        "1. `GEMINI.md` (universal behavior, authorship, security laws, and byte caps)\n"
        "2. `.agents/AGENTS.md` (workspace persona overlay, enabled modules, and skill dispatch table)\n"
        "3. Load relevant `skills/<skill-name>/SKILL.md` modules strictly on demand.\n\n"
        "Manage modules anytime: `python scripts/core/aiea_cli.py modules list|add|remove`\n"
        "Run system integrity checks: `python scripts/core/aiea_cli.py ops doctor`\n"
    )
    (target_root / "CLAUDE.md").write_text(pointer_body, encoding="utf-8")
    (target_root / "AGENTS.md").write_text(pointer_body, encoding="utf-8")

    config_dir = target_root / "config"
    config_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(templates_dir / "credentials.template.json", config_dir / "credentials.template.json")

    enable_google = bool(modules.get("cloud_sync", False))
    env_path = target_root / ".env"
    if not env_path.exists():
        env_text = (
            f'AIEA_USER_NAME="{user_name}"\n'
            f'AIEA_ASSISTANT_NAME="{assistant_name}"\n'
            f'AIEA_ORG_NAME="{org_name}"\n'
            f'AIEA_ENABLE_GOOGLE_SYNC="{"true" if enable_google else "false"}"\n'
            'GOOGLE_DRIVE_ROOT_FOLDER_ID=""\n'
        )
        env_path.write_text(env_text, encoding="utf-8")

    para_folders = [
        "0 - Inbox & Intake",
        "1 - Projects",
        "2 - Areas",
        "3 - Playbooks & SOPs",
        "4 - Resources & Vault",
    ]
    for folder in para_folders:
        p = target_root / "vault" / folder
        p.mkdir(parents=True, exist_ok=True)
        keep = p / ".gitkeep"
        if not keep.exists():
            keep.write_text("", encoding="utf-8")

    sphere_map_lines = [f'    "{workspace_name}": ROOT_DIR,']
    if modules.get("multi_sphere_workspaces"):
        for sp in sphere_list:
            if sp == workspace_name:
                continue
            sp_dir = target_root / "spheres" / sp
            sp_dir.mkdir(parents=True, exist_ok=True)
            (sp_dir / ".gitkeep").write_text("", encoding="utf-8")
            sphere_map_lines.append(f'    "{sp}": os.path.join(ROOT_DIR, "spheres", "{sp}"),')

    paths_py = config_dir / "workspace_paths.py"
    paths_py.write_text(
        '"""Canonical sphere paths for your AIEA OS."""\n\n'
        "import os\n\n"
        "ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))\n"
        "SPHERE_PATHS = {\n" + "\n".join(sphere_map_lines) + "\n}\n",
        encoding="utf-8",
    )

    manifest = {
        "template_version": "2.0.0",
        "user_name": user_name,
        "org_name": org_name,
        "assistant_name": assistant_name,
        "workspace_name": workspace_name,
        "preset": preset,
        "ide_targets": ide_list,
        "modules": modules,
        "spheres": sphere_list,
    }
    save_manifest(str(target_root), manifest)
    regenerate_agents_overlay(str(target_root), manifest)


def _ask_yes_no(prompt: str, default: bool) -> bool:
    hint = "Y/n" if default else "y/N"
    raw = input(f"{prompt} ({hint}): ").strip().lower()
    if not raw:
        return default
    return raw in {"y", "yes", "true", "1"}


def run_interactive_questionnaire() -> Dict:
    """Walk the operator through needs, IDE targets, preset, and modular toggles."""
    print("\n=== AI Executive Assistant (AIEA) OS Setup Questionnaire ===\n")
    user_name = input("1. Your full name [Operator]: ").strip() or "Operator"
    org_name = input("2. Business or primary focus [Independent Practice]: ").strip() or "Independent Practice"
    assistant_name = input("3. Assistant persona name (e.g., Atlas, Jarvis, Friday) [Atlas]: ").strip() or "Atlas"
    workspace_name = input("4. Primary HQ workspace name [Executive_HQ]: ").strip() or "Executive_HQ"

    print("\n5. Which Agent IDE(s) will you use? (comma-separated, e.g., antigravity, claude_code, cursor, windsurf, codex)")
    raw_ides = input("   Selection [all]: ").strip()
    ide_targets = (
        [s.strip() for s in raw_ides.split(",") if s.strip()]
        if raw_ides and raw_ides.lower() != "all"
        else ["antigravity", "claude_code", "codex_cursor_windsurf"]
    )

    print("\n6. Choose your starting infrastructure preset:")
    print("   - lite     : Local PARA vault + core rules + doctor checks (lowest friction)")
    print("   - standard : Core + Executive Cadence/KSOPs + Telemetry Gate + Draft-Only Outreach (Recommended)")
    print("   - full     : Everything in Standard + Multi-Sphere Workspaces + Optional Google Drive Sync")
    print("   - custom   : Pick each module manually")
    preset_choice = input("   Preset [standard]: ").strip().lower() or "standard"
    if preset_choice not in {"lite", "standard", "full", "custom"}:
        preset_choice = "standard"

    base_mods = dict(PRESETS["standard"] if preset_choice == "custom" else PRESETS[preset_choice])
    customize = preset_choice == "custom" or _ask_yes_no("\n7. Review or toggle individual modules now?", False)
    if customize:
        print("\n   Toggle individual infrastructure modules:")
        for key, meta in AVAILABLE_MODULES.items():
            base_mods[key] = _ask_yes_no(f"   - Enable {meta['label']} ({key})?", base_mods.get(key, False))
        preset_choice = "custom"

    spheres = [workspace_name]
    if base_mods.get("multi_sphere_workspaces"):
        extra = input("\n8. Extra sphere folder names (comma-separated, optional) [Client_Work, Personal]: ").strip()
        if extra:
            spheres.extend([s.strip() for s in extra.split(",") if s.strip()])

    install_global = _ask_yes_no("\n9. Also write global ~/.gemini/GEMINI.md (for Antigravity machine-wide rules)?", False)
    return {
        "user_name": user_name,
        "org_name": org_name,
        "assistant_name": assistant_name,
        "workspace_name": workspace_name,
        "preset": preset_choice,
        "ide_targets": ide_targets,
        "modules": base_mods,
        "spheres": spheres,
        "install_global_gemini": install_global,
    }


def run_temp_smoke_test() -> int:
    """Verify lite, standard, and full presets plus modules add/remove in temp sandboxes."""
    for preset_name in ("lite", "standard", "full"):
        with tempfile.TemporaryDirectory(prefix=f"aiea_smoke_{preset_name}_") as tmpdir:
            tmp_path = Path(tmpdir)
            for sub in ("templates", "skills", "scripts", "docs"):
                shutil.copytree(STARTER_ROOT / sub, tmp_path / sub)
            for doc_name in ("README.md", "START_HERE_CHATBOT_PROMPT.md", "LICENSE"):
                src_doc = STARTER_ROOT / doc_name
                if src_doc.exists():
                    shutil.copyfile(src_doc, tmp_path / doc_name)
            mods = dict(PRESETS[preset_name])
            spheres = ["Executive_HQ", "Client_Work"] if mods.get("multi_sphere_workspaces") else ["Executive_HQ"]
            bootstrap_workspace(
                target_root=tmp_path,
                user_name="Alex Mercer",
                org_name="Mercer Operations LLC",
                assistant_name="Atlas",
                workspace_name="Executive_HQ",
                modules=mods,
                preset=preset_name,
                spheres=spheres,
                install_global_gemini=False,
            )
            for required in ("GEMINI.md", "CLAUDE.md", "AGENTS.md", os.path.join(".agents", "AGENTS.md"), os.path.join("config", "aiea_manifest.json")):
                if not (tmp_path / required).exists():
                    raise FileNotFoundError(f"[{preset_name}] missing generated file: {required}")

            cli = str(tmp_path / "scripts" / "core" / "aiea_cli.py")
            if preset_name == "lite":
                subprocess.run([sys.executable, cli, "modules", "add", "cloud_sync"], cwd=str(tmp_path), check=True)
                subprocess.run([sys.executable, cli, "modules", "remove", "cloud_sync"], cwd=str(tmp_path), check=True)

            res = subprocess.run([sys.executable, cli, "ops", "doctor"], cwd=str(tmp_path), check=False)
            if res.returncode != 0:
                return res.returncode
    return 0


def main() -> int:
    """Run interactive questionnaire, preset/manifest install, or smoke verification."""
    parser = argparse.ArgumentParser(description="Bootstrap your AI Executive Assistant (AIEA) OS.")
    parser.add_argument("--test-temp-dir", action="store_true", help="Smoke-test all presets and module toggles.")
    parser.add_argument("--preset", choices=["lite", "standard", "full"], help="Apply preset non-interactively.")
    parser.add_argument("--config", default="", help="Path to JSON manifest exported from onboarding chat.")
    args = parser.parse_args()

    if args.test_temp_dir:
        return run_temp_smoke_test()

    if args.config:
        cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
        preset = cfg.get("preset", "standard")
        mods = dict(PRESETS.get(preset if preset in PRESETS else "standard"))
        mods.update(cfg.get("modules", {}))
        bootstrap_workspace(
            target_root=STARTER_ROOT,
            user_name=cfg.get("user_name", "Operator"),
            org_name=cfg.get("org_name", "Independent Practice"),
            assistant_name=cfg.get("assistant_name", "Atlas"),
            workspace_name=cfg.get("workspace_name", "Executive_HQ"),
            modules=mods,
            preset=preset,
            ide_targets=cfg.get("ide_targets"),
            spheres=cfg.get("spheres"),
            install_global_gemini=bool(cfg.get("install_global_gemini", False)),
        )
    elif args.preset:
        bootstrap_workspace(
            target_root=STARTER_ROOT,
            user_name="Operator",
            org_name="Independent Practice",
            assistant_name="Atlas",
            workspace_name="Executive_HQ",
            modules=dict(PRESETS[args.preset]),
            preset=args.preset,
            spheres=["Executive_HQ", "Client_Work"] if args.preset == "full" else ["Executive_HQ"],
        )
    else:
        answers = run_interactive_questionnaire()
        bootstrap_workspace(target_root=STARTER_ROOT, **answers)

    print("\n[SUCCESS] AIEA workspace configured. Running ops doctor...\n")
    res = subprocess.run(
        [sys.executable, str(STARTER_ROOT / "scripts" / "core" / "aiea_cli.py"), "ops", "doctor"],
        cwd=str(STARTER_ROOT),
        check=False,
    )
    return res.returncode


if __name__ == "__main__":
    raise SystemExit(main())
