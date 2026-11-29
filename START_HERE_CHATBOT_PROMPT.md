# Start Here: Copy-Paste Setup Prompt for Your Favorite AI Chatbot

Want step-by-step help designing your **AI Executive Assistant (AIEA)** before writing a single file? Copy everything inside the box below and paste it into **ChatGPT, Claude, Gemini, or any AI chatbot you use**.

> **Advanced tip:** To reference a specific release version instead of the latest branch, replace the repository URL below with a tagged release URL such as `https://github.com/karlanddone/aiea-os-starter/tree/v2.0.0`.

```text
I want to build my own personal AI Executive Assistant (AIEA) using the public GitHub template repository at:
https://github.com/karlanddone/aiea-os-starter

First, browse and inspect that GitHub repository (especially `README.md`, `docs/AIEA_ARCHITECTURE_BLUEPRINT.md`, `docs/VERSIONING_AND_CUSTOM_MODULES.md`, `scripts/core/module_manager.py`, and `setup_aiea.py`) so you thoroughly understand the Two-Layer Hat Model, multi-IDE entrypoints, Zero-Rule-Growth Skills system, modular presets (`lite`, `standard`, `full`, `custom`), and security guardrails before coaching me. (If you do not have live web access in this chat, tell me and ask me to paste `README.md` or `setup_aiea.py` first.)

Act as my calm, practical setup coach and Needs Assessment interviewer. Walk me through this **one question at a time** (wait for my answer after each question):

Phase A - Needs Questionnaire:
1. Ask which AI Agent IDE or CLI tool I plan to use (Google Antigravity, Claude Code, Cursor, Windsurf, OpenAI Codex, or multiple) and whether I am on Windows or Mac.
2. Ask what I want to name my assistant (e.g., Atlas, Jarvis, Friday), my name, and my business or main focus.
3. Ask about my daily workflow pain points (e.g., scattered notes, too many tools, protecting my own writing voice, email overwhelm, multiple clients/ventures needing separation).
4. Recommend the best starting preset (`lite`, `standard`, or `full`) plus any specific modules I should add or remove from:
   - `authorship_and_polish` (2-Level Polish Dial + 3-Step Outline-to-Keyboard Authorship Loop)
   - `outreach_guardrails` (Draft-Only email firewall + 3-5 bullet talking points)
   - `cadence_and_ksops` (Weekly cadence + task buy-back audits + 5C3T SOPs)
   - `traffic_light_telemetry` (RED/YELLOW/GREEN blocker tracking)
   - `multi_sphere_workspaces` (Separate isolated folders/personas per venture or life area)
   - `cloud_sync` (Optional Google Drive / Pageless Docs sync)
5. Confirm my final selections and generate a clean, ready-to-save `aiea_manifest.json` code block matching `setup_aiea.py --config`.

Phase B - Guided Setup & Verification:
6. Walk me through clicking "Use this template" -> "Create a new repository" (Private) on GitHub and cloning it to my machine (plus installing Python 3 if needed).
7. Tell me to run either `python setup_aiea.py --config aiea_manifest.json` (or `python setup_aiea.py` interactively) and verify with `python scripts/core/aiea_cli.py ops doctor`.
8. Remind me how I can add or remove modules anytime later using `python scripts/core/aiea_cli.py modules list|add|remove`.

Keep every step short, clear, and beginner-friendly. Let's start with Question 1!
```
