"""Per-workspace RED/YELLOW/GREEN telemetry gate for AIEA OS."""

import json
import os
from datetime import datetime
from typing import Dict, List


def _telemetry_paths(root_dir: str) -> tuple[str, str]:
    json_path = os.path.join(root_dir, "config", "traffic_light_telemetry.json")
    md_path = os.path.join(root_dir, "TRAFFIC_LIGHT_GATE.md")
    return json_path, md_path


def load_telemetry(root_dir: str) -> Dict:
    """Load telemetry state JSON, returning an empty state if missing."""
    json_path, _ = _telemetry_paths(root_dir)
    if not os.path.exists(json_path):
        return {"flags": [], "resolved": []}
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_telemetry(root_dir: str, data: Dict) -> None:
    """Persist telemetry JSON and render human-readable TRAFFIC_LIGHT_GATE.md."""
    json_path, md_path = _telemetry_paths(root_dir)
    os.makedirs(os.path.dirname(json_path), exist_ok=True)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    lines: List[str] = [
        "# Traffic Light Telemetry Gate",
        "",
        "| ID | Workspace | Level | Summary | Logged At |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for item in data.get("flags", []):
        lines.append(
            f"| {item['id']} | {item['workspace']} | {item['level']} | "
            f"{item['summary']} | {item['logged_at']} |"
        )
    if not data.get("flags"):
        lines.append("| - | All | GREEN | Zero active blockers | - |")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def log_flag(root_dir: str, workspace: str, level: str, summary: str) -> Dict:
    """Record a RED or YELLOW flag for a workspace."""
    norm_level = level.upper()
    if norm_level not in {"RED", "YELLOW"}:
        raise ValueError("Telemetry level must be RED or YELLOW.")
    data = load_telemetry(root_dir)
    prefix = "RED" if norm_level == "RED" else "YEL"
    next_num = len(data.get("flags", [])) + len(data.get("resolved", [])) + 1
    entry = {
        "id": f"{prefix}-{next_num:03d}",
        "workspace": workspace,
        "level": norm_level,
        "summary": summary.strip(),
        "logged_at": datetime.now().isoformat(timespec="seconds"),
    }
    data.setdefault("flags", []).append(entry)
    save_telemetry(root_dir, data)
    return entry


def resolve_flag(root_dir: str, workspace: str, flag_id: str) -> bool:
    """Resolve an active flag matching workspace and flag_id."""
    data = load_telemetry(root_dir)
    active = data.get("flags", [])
    kept = []
    matched = None
    for item in active:
        if item["id"] == flag_id and item["workspace"].lower() == workspace.lower():
            item["resolved_at"] = datetime.now().isoformat(timespec="seconds")
            matched = item
        else:
            kept.append(item)
    if not matched:
        return False
    data["flags"] = kept
    data.setdefault("resolved", []).append(matched)
    save_telemetry(root_dir, data)
    return True
