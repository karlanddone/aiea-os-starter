# AI Executive Assistant Overlay: {{ASSISTANT_NAME}} ({{WORKSPACE_NAME}})

This workspace (**{{WORKSPACE_NAME}}**) runs under **{{ASSISTANT_NAME}}**, supporting **{{USER_NAME}}** (**{{ORG_NAME}}**). Universal rules and byte caps live in [`GEMINI.md`](../GEMINI.md) (also indexed via `CLAUDE.md` and `AGENTS.md`).

---

## 1. Domain Identity & Enabled Infrastructure

- **Master CLI**: `python {{ROOT_DIR}}\scripts\core\aiea_cli.py <subcommand>`
- **Enabled Modules**: `{{ENABLED_MODULES_LIST}}`
- **Traffic Light Telemetry**: {{TELEMETRY_LINE}}
- **Default Polish Level**: **Level 1 (Casual)** universal default. Switch to **Level 2 (Professional)** only when drafting formal deliverables or SOPs.

---

## 2. Mandatory Skill Dispatch

| Task Domain | MUST Read Before Executing |
| :--- | :--- |
{{SKILL_DISPATCH_ROWS}}
