# Changelog

All notable updates to the **AI Executive Assistant (AIEA) OS Starter** template are documented in this file.

## [2.0.0] - 2026-11-29

### Added
- **Universal Needs Questionnaire** in `setup_aiea.py` and `START_HERE_CHATBOT_PROMPT.md` with three presets (`lite`, `standard`, `full`) plus `custom` module selection and JSON manifest support (`--config aiea_manifest.json`).
- **Live Modular Infrastructure Toggling** via `scripts/core/module_manager.py` and `aiea_cli.py modules list|add|remove`, keeping `.agents/AGENTS.md` and `.env` dynamically synced with `config/aiea_manifest.json`.
- **Release Version Pinning & Custom Module Guide** (`docs/VERSIONING_AND_CUSTOM_MODULES.md`) plus tagged GitHub releases (`v1.0.0`, `v1.1.0`, `v2.0.0`).
- **Gate 6 Manifest Parity Check** inside `integrity_doctor_engine.py`.

## [1.1.0] - 2026-11-29

### Added
- Multi-IDE compatibility across Google Antigravity, Claude Code (`CLAUDE.md`), OpenAI Codex, Cursor, and Windsurf (`AGENTS.md`).
- Copy-paste onboarding prompt (`START_HERE_CHATBOT_PROMPT.md` and inline `README.md` guide) so operators can paste into ChatGPT, Claude, or Gemini for guided step-by-step setup.

## [1.0.0] - 2026-11-29

### Added
- Initial public release of the **AI Executive Assistant (AIEA) OS Starter** template repository.
- Interactive `setup_aiea.py` bootstrap wizard (supports personalized persona naming, custom spheres, PARA vault creation, and `--test-temp-dir` smoke verification).
- Modernized **2-Level Polish Dial** (Level 1 Casual default, Level 2 Professional & Academic collaboration), **3-Step Outline-to-Keyboard Authorship Loop**, and **Dynamic Epistemic Switch** in `templates/GEMINI.template.md`.
- **Zero-Rule-Growth Law** & on-demand `skills/` modules (`aiea-cli-runbooks`, `executive-cadence-and-ksops`, `bootstrap-new-workspace`).
- Portable `scripts/core/` engines: `aiea_cli.py`, `guardrails.py`, `integrity_doctor_engine.py`, `traffic_light_gate.py`, `git_sync_engine.py`, and optional Google Docs `sync_engine.py`.
- Full architectural blueprint in `docs/AIEA_ARCHITECTURE_BLUEPRINT.md`.
