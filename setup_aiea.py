"""Interactive bootstrap wizard for AI Executive Assistant (AIEA) OS Starter."""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict

STARTER_ROOT = Path(__file__).resolve().parent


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
    enable_google: bool,
    install_global_gemini: bool = False,
) -> None:
    """Populate personalized GEMINI.md, AGENTS.md, PARA vault, and config files."""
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

    agents_dir = target_root / ".agents"
    agents_dir.mkdir(parents=True, exist_ok=True)
    agents_text = _render_template(templates_dir / "AGENTS.template.md", replacements)
    (agents_dir / "AGENTS.md").write_text(agents_text, encoding="utf-8")

    # Root IDE-agnostic entrypoints (Claude Code, Codex, Cursor, Windsurf, etc.)
    pointer_body = (
        f"# AI Executive Assistant (AIEA) OS Entrypoint ({assistant_name})\n\n"
        f"Before acting in **{workspace_name}**, read:\n"
        "1. `GEMINI.md` (universal behavior, 2-Level Polish Dial, 3-Step Authorship Loop, security laws, and byte-cap rules)\n"
        "2. `.agents/AGENTS.md` (workspace persona overlay and skill dispatch table)\n"
        "3. Load relevant `skills/<skill-name>/SKILL.md` modules strictly on demand before running CLI pipelines.\n\n"
        f"Run system integrity checks with: `python scripts/core/aiea_cli.py ops doctor`\n"
    )
    (target_root / "CLAUDE.md").write_text(pointer_body, encoding="utf-8")
    (target_root / "AGENTS.md").write_text(pointer_body, encoding="utf-8")

    config_dir = target_root / "config"
    config_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(templates_dir / "credentials.template.json", config_dir / "credentials.template.json")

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

    paths_py = config_dir / "workspace_paths.py"
    paths_py.write_text(
        '"""Canonical sphere paths for your AIEA OS."""\n\n'
        "import os\n\n"
        "ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))\n"
        "SPHERE_PATHS = {\n"
        f'    "{workspace_name}": ROOT_DIR,\n'
        "}\n",
        encoding="utf-8",
    )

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


def run_temp_smoke_test() -> int:
    """Create a temporary sandbox copy, run bootstrap, and execute ops doctor."""
    with tempfile.TemporaryDirectory(prefix="aiea_smoke_") as tmpdir:
        tmp_path = Path(tmpdir)
        for sub in ("templates", "skills", "scripts", "docs"):
            shutil.copytree(STARTER_ROOT / sub, tmp_path / sub)
        bootstrap_workspace(
            target_root=tmp_path,
            user_name="Alex Mercer",
            org_name="Mercer Operations LLC",
            assistant_name="Atlas",
            workspace_name="Executive_HQ",
            enable_google=False,
            install_global_gemini=False,
        )
        for required in ("GEMINI.md", "CLAUDE.md", "AGENTS.md", os.path.join(".agents", "AGENTS.md")):
            if not (tmp_path / required).exists():
                raise FileNotFoundError(f"Smoke test missing generated entrypoint: {required}")
        res = subprocess.run(
            [sys.executable, str(tmp_path / "scripts" / "core" / "aiea_cli.py"), "ops", "doctor"],
            cwd=str(tmp_path),
            check=False,
        )
        return res.returncode


def main() -> int:
    """Run interactive wizard or non-interactive temporary smoke test."""
    parser = argparse.ArgumentParser(description="Bootstrap your AI Executive Assistant (AIEA) OS.")
    parser.add_argument("--test-temp-dir", action="store_true", help="Run isolated smoke test in a temp directory.")
    args = parser.parse_args()

    if args.test_temp_dir:
        return run_temp_smoke_test()

    print("\n=== AI Executive Assistant (AIEA) OS Setup Wizard ===\n")
    user_name = input("Your full name: ").strip() or "Operator"
    org_name = input("Business or organization name: ").strip() or "Independent Practice"
    assistant_name = input("Choose your assistant persona name [Atlas]: ").strip() or "Atlas"
    workspace_name = input("Primary workspace name [Executive_HQ]: ").strip() or "Executive_HQ"
    enable_google = input("Enable optional Google Drive/Docs sync? (y/N): ").strip().lower() == "y"
    install_global = input("Also write global ~/.gemini/GEMINI.md? (y/N): ").strip().lower() == "y"

    bootstrap_workspace(
        target_root=STARTER_ROOT,
        user_name=user_name,
        org_name=org_name,
        assistant_name=assistant_name,
        workspace_name=workspace_name,
        enable_google=enable_google,
        install_global_gemini=install_global,
    )
    print("\n[SUCCESS] AIEA workspace initialized. Running ops doctor...\n")
    res = subprocess.run(
        [sys.executable, str(STARTER_ROOT / "scripts" / "core" / "aiea_cli.py"), "ops", "doctor"],
        cwd=str(STARTER_ROOT),
        check=False,
    )
    return res.returncode


if __name__ == "__main__":
    raise SystemExit(main())
