# Versioning, Release Pinning & Custom Modules (Advanced Guide)

Most users can start on the latest `main` branch and toggle modules with `aiea_cli.py modules add/remove`. For teams or advanced operators who want strict reproducibility or custom extensions, this guide covers release pinning and custom adapters.

---

## 1. Referencing or Pinning a Specific Template Version

Every major milestone of `aiea-os-starter` is tagged in Git (`v1.0.0`, `v1.1.0`, `v2.0.0`, etc.):

- **View available release tags**:
  ```bash
  git tag -l
  ```
- **Pin your cloned copy to a specific release**:
  ```bash
  git checkout v2.0.0
  ```
- **Ask an AI chatbot about a specific release**:
  Point the prompt in [`START_HERE_CHATBOT_PROMPT.md`](../START_HERE_CHATBOT_PROMPT.md) directly at a tagged GitHub tree URL, for example:
  `https://github.com/karlanddone/aiea-os-starter/tree/v2.0.0`

---

## 2. Adding or Removing Infrastructure Modules Anytime

All active choices from the initial questionnaire live inside `config/aiea_manifest.json`. You do not need to re-run full setup to change your stack:

```bash
# Inspect all modules and current ON/OFF state
python scripts/core/aiea_cli.py modules list

# Enable an optional capability later (refreshes .agents/AGENTS.md and .env)
python scripts/core/aiea_cli.py modules add cloud_sync
python scripts/core/aiea_cli.py modules add multi_sphere_workspaces

# Disable a module you do not use
python scripts/core/aiea_cli.py modules remove traffic_light_telemetry
```

### Available Module Keys
| Module Key | What It Controls |
| :--- | :--- |
| `authorship_and_polish` | 2-Level Polish Dial and 3-Step Outline-to-Keyboard Authorship Loop |
| `outreach_guardrails` | Draft-Only outreach firewall and 3-5 bullet outreach gate |
| `cadence_and_ksops` | Executive Cadence & 5C3T SOP skill dispatch |
| `traffic_light_telemetry` | Per-workspace `TRAFFIC_LIGHT_GATE.md` RED/YELLOW/GREEN logging |
| `multi_sphere_workspaces` | Isolated domain workspace overlays and `spheres/` paths |
| `cloud_sync` | Optional Google Drive / Pageless Docs push adapter |

---

## 3. Building Custom Adapters Without Breaking `ops doctor`

1. Place custom helper modules inside `scripts/custom/` (never bloat `GEMINI.md` or `.agents/AGENTS.md`).
2. Add your own `skills/<custom-skill>/SKILL.md` file and reference it from your local `.agents/AGENTS.md`.
3. Run `python scripts/core/aiea_cli.py ops doctor` after edits to verify all 6 integrity gates pass cleanly.
