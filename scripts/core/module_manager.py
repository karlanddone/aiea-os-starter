"""Modular infrastructure registry and manifest manager for AIEA OS Starter."""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, List

AVAILABLE_MODULES: Dict[str, Dict[str, str]] = {
    "authorship_and_polish": {
        "label": "2-Level Polish Dial & 3-Step Authorship Loop",
        "description": "Protects human voice with light cleanup (Level 1) or collaborative tightening (Level 2).",
        "skill": "",
    },
    "outreach_guardrails": {
        "label": "Draft-Only Outreach & Bullet Gate",
        "description": "Blocks autonomous email sends and structures messages as 3-5 bullet talking points.",
        "skill": "",
    },
    "cadence_and_ksops": {
        "label": "Executive Cadence & 5C3T KSOPs",
        "description": "Adds weekly time-block discipline, task buy-back audits, and 5C3T SOP formatting.",
        "skill": "| Weekly time-blocking or 5C3T SOP creation | [`skills/executive-cadence-and-ksops/SKILL.md`](../skills/executive-cadence-and-ksops/SKILL.md) |",
    },
    "traffic_light_telemetry": {
        "label": "Traffic Light Telemetry Gate",
        "description": "Tracks active RED/YELLOW/GREEN workflow blockers in TRAFFIC_LIGHT_GATE.md.",
        "skill": "",
    },
    "multi_sphere_workspaces": {
        "label": "Multi-Sphere Isolated Workspaces",
        "description": "Supports separate domain personas and air-gapped workspace paths.",
        "skill": "| Bootstrapping or managing domain spheres | [`skills/bootstrap-new-workspace/SKILL.md`](../skills/bootstrap-new-workspace/SKILL.md) |",
    },
    "cloud_sync": {
        "label": "Optional Google Drive / Docs Sync",
        "description": "Connects optional Markdown-to-Pageless Google Docs pushing when configured.",
        "skill": "",
    },
}

PRESETS: Dict[str, Dict[str, bool]] = {
    "lite": {
        "authorship_and_polish": True,
        "outreach_guardrails": False,
        "cadence_and_ksops": False,
        "traffic_light_telemetry": False,
        "multi_sphere_workspaces": False,
        "cloud_sync": False,
    },
    "standard": {
        "authorship_and_polish": True,
        "outreach_guardrails": True,
        "cadence_and_ksops": True,
        "traffic_light_telemetry": True,
        "multi_sphere_workspaces": False,
        "cloud_sync": False,
    },
    "full": {k: True for k in AVAILABLE_MODULES},
}


def manifest_path(root_dir: str) -> Path:
    """Return canonical path to config/aiea_manifest.json."""
    return Path(root_dir) / "config" / "aiea_manifest.json"


def load_manifest(root_dir: str) -> Dict:
    """Load config/aiea_manifest.json, returning a sensible default if missing."""
    mp = manifest_path(root_dir)
    if not mp.exists():
        return {
            "template_version": "2.0.0",
            "preset": "standard",
            "modules": dict(PRESETS["standard"]),
            "ide_targets": ["antigravity", "claude_code", "codex_cursor_windsurf"],
            "spheres": ["Executive_HQ"],
        }
    return json.loads(mp.read_text(encoding="utf-8"))


def save_manifest(root_dir: str, manifest: Dict) -> None:
    """Save config/aiea_manifest.json atomically."""
    mp = manifest_path(root_dir)
    mp.parent.mkdir(parents=True, exist_ok=True)
    manifest["updated_at"] = datetime.now().isoformat(timespec="seconds")
    mp.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def render_skill_dispatch_rows(modules: Dict[str, bool]) -> str:
    """Build Markdown table rows for currently enabled modular skills."""
    rows: List[str] = [
        "| Running CLI checks, modules, telemetry, or git sync | [`skills/aiea-cli-runbooks/SKILL.md`](../skills/aiea-cli-runbooks/SKILL.md) |"
    ]
    for key, meta in AVAILABLE_MODULES.items():
        if modules.get(key) and meta["skill"]:
            rows.append(meta["skill"])
    return "\n".join(rows)


def regenerate_agents_overlay(root_dir: str, manifest: Dict) -> None:
    """Regenerate .agents/AGENTS.md and .env Google toggle from current manifest."""
    root = Path(root_dir)
    tmpl_file = root / "templates" / "AGENTS.template.md"
    if not tmpl_file.exists():
        return

    modules = manifest.get("modules", {})
    replacements = {
        "USER_NAME": manifest.get("user_name", "Operator"),
        "ORG_NAME": manifest.get("org_name", "Independent Practice"),
        "ASSISTANT_NAME": manifest.get("assistant_name", "Atlas"),
        "WORKSPACE_NAME": manifest.get("workspace_name", "Executive_HQ"),
        "ROOT_DIR": str(root),
        "SKILL_DISPATCH_ROWS": render_skill_dispatch_rows(modules),
        "TELEMETRY_LINE": (
            "Enabled (`TRAFFIC_LIGHT_GATE.md` and `config/traffic_light_telemetry.json`)."
            if modules.get("traffic_light_telemetry")
            else "Disabled (enable anytime via `python scripts/core/aiea_cli.py modules add traffic_light_telemetry`)."
        ),
        "ENABLED_MODULES_LIST": ", ".join(sorted(k for k, v in modules.items() if v)) or "core_only",
    }
    text = tmpl_file.read_text(encoding="utf-8")
    for k, v in replacements.items():
        text = text.replace(f"{{{{{k}}}}}", v)

    agents_dir = root / ".agents"
    agents_dir.mkdir(parents=True, exist_ok=True)
    (agents_dir / "AGENTS.md").write_text(text, encoding="utf-8")

    env_file = root / ".env"
    if env_file.exists():
        lines = env_file.read_text(encoding="utf-8").splitlines()
        new_val = "true" if modules.get("cloud_sync") else "false"
        updated = []
        seen = False
        for line in lines:
            if line.startswith("AIEA_ENABLE_GOOGLE_SYNC="):
                updated.append(f'AIEA_ENABLE_GOOGLE_SYNC="{new_val}"')
                seen = True
            else:
                updated.append(line)
        if not seen:
            updated.append(f'AIEA_ENABLE_GOOGLE_SYNC="{new_val}"')
        env_file.write_text("\n".join(updated) + "\n", encoding="utf-8")


def list_modules(root_dir: str) -> List[Dict]:
    """Return all available modules with enabled/disabled state."""
    manifest = load_manifest(root_dir)
    mods = manifest.get("modules", {})
    out: List[Dict] = []
    for key, meta in AVAILABLE_MODULES.items():
        out.append({
            "name": key,
            "enabled": bool(mods.get(key, False)),
            "label": meta["label"],
            "description": meta["description"],
        })
    return out


def set_module_state(root_dir: str, module_name: str, enabled: bool) -> Dict:
    """Enable or disable a module and refresh manifest + overlays."""
    if module_name not in AVAILABLE_MODULES:
        valid = ", ".join(sorted(AVAILABLE_MODULES.keys()))
        raise ValueError(f"Unknown module '{module_name}'. Valid modules: {valid}")
    manifest = load_manifest(root_dir)
    manifest.setdefault("modules", {})[module_name] = enabled
    manifest["preset"] = "custom"
    save_manifest(root_dir, manifest)
    regenerate_agents_overlay(root_dir, manifest)
    return manifest
