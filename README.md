# AI Executive Assistant (AIEA) OS Starter

Build your own persistent, local-first **AI Executive Assistant (AIEA)** in under five minutes. Works seamlessly with **Google Antigravity, Claude Code, Cursor, Windsurf, OpenAI Codex, or any Agent IDE**.

Traditional AI chat sessions forget your context every time you open a new window. This starter template gives you a structured, local-first operating system with:
- **Multi-IDE Instruction Entrypoints** (`GEMINI.md`, `CLAUDE.md`, `AGENTS.md`, and `.agents/AGENTS.md`) so Antigravity, Claude Code, Cursor, Windsurf, and Codex all share the exact same OS rules without duplicating config
- A **Zero-Rule-Growth Skills System** (`skills/*/SKILL.md`) so your AI loads detailed runbooks only when needed without bloating its context window
- Built-in **Security & Authorship Guardrails** (Draft-Only email firewall, local secret scanner, 3-Step Outline-to-Keyboard human authorship loop)
- **Automated Integrity Checks (`ops doctor`)** and **Traffic Light Telemetry** across your workspaces

---

## Need Help Setting This Up? Copy-Paste Into Any AI Chatbot

If you want ChatGPT, Claude, or Gemini to guide you step by step (naming your assistant, structuring your workspaces, and running setup for your specific Agent IDE), copy the full onboarding prompt from [`START_HERE_CHATBOT_PROMPT.md`](START_HERE_CHATBOT_PROMPT.md) and paste it into any chatbot, or grab the short version here:

```text
I want to build my own personal AI Executive Assistant (AIEA) using https://github.com/karlanddone/aiea-os-starter.
First, browse and read that GitHub repo (especially README.md, docs/AIEA_ARCHITECTURE_BLUEPRINT.md, docs/VERSIONING_AND_CUSTOM_MODULES.md, scripts/core/module_manager.py, and setup_aiea.py) so you understand the full architecture before guiding me.
Then run a Needs Questionnaire one question at a time:
1. Ask which Agent IDE I use (Antigravity, Claude Code, Cursor, Windsurf, Codex, etc.), my OS, my assistant's name, and my workflow pain points.
2. Recommend a starting preset (lite, standard, full, or custom) and help me pick which modules to include, then generate a ready-to-save aiea_manifest.json file.
3. Walk me through clicking "Use this template" (Private repo), cloning it, and running `python setup_aiea.py --config aiea_manifest.json` (or interactive `python setup_aiea.py`).
4. Help me verify with `python scripts/core/aiea_cli.py ops doctor` and show how to toggle modules anytime with `modules list|add|remove`.
```

---

## System Architecture

```mermaid
flowchart TD
    subgraph Layer_1 ["Layer 1: Global Operating System (GEMINI.md / CLAUDE.md / AGENTS.md)"]
        GEM["<b>Universal Directives</b><br>2-Level Polish Dial, 3-Step Authorship,<br>Epistemic Switch, Draft-Only Firewall"]
    end

    subgraph Layer_2 ["Layer 2: Domain Overlays (.agents/AGENTS.md)"]
        P1["<b>Primary HQ</b><br>Your Main Executive Assistant"]
        P2["<b>Client / Creative Sphere</b><br>Scoped Domain Persona"]
        P3["<b>Personal / Finance Sphere</b><br>Isolated Context Boundary"]
    end

    subgraph Layer_3 ["Layer 3: Skills & Core CLI (scripts/core/aiea_cli.py)"]
        SK["<b>On-Demand Skills</b><br>Loaded only when triggered"]
        DOC["<b>ops doctor</b><br>7-Gate Hygiene & Secret Check"]
        GATE["<b>Traffic Light Gate</b><br>RED / YELLOW / GREEN Tracking"]
        SYNC["<b>Git & Optional Drive Sync</b><br>Automated Session Closeout"]
    end

    GEM --> P1
    GEM --> P2
    GEM --> P3
    P1 --> SK
    P1 --> DOC
    P1 --> GATE
    P1 --> SYNC
```

---

## 5-Minute Quick Start

### 1. Create Your Own Copy
Click **"Use this template"** -> **"Create a new repository"** on GitHub (set visibility to **Private** for your personal assistant), then clone your new repo locally:

```bash
git clone https://github.com/YOUR_USERNAME/your-aiea-os.git
cd your-aiea-os
```

### 2. Run the Needs Questionnaire & Setup Wizard
Run the setup script to walk through the needs questionnaire, choose your starting infrastructure preset (`lite`, `standard`, `full`, or `custom`), and generate only the modules you need:

```bash
python setup_aiea.py
```

Or pass a preset / manifest exported from your chatbot onboarding session:

```bash
python setup_aiea.py --preset standard
python setup_aiea.py --config aiea_manifest.json
```

The wizard creates:
- `config/aiea_manifest.json` (your chosen modules, preset, and Agent IDE targets)
- Your personalized `GEMINI.md` (plus optional `~/.gemini/GEMINI.md`)
- Root `CLAUDE.md` (for Claude Code) and `AGENTS.md` (for Codex, Cursor, Windsurf, and other Agent IDEs)
- Your dynamic domain overlay at `.agents/AGENTS.md` (wired strictly to the modules you enabled)
- Your clean PARA folder structure inside `vault/` (`0 - Inbox & Intake`, `1 - Projects`, `2 - Areas`, `3 - Playbooks & SOPs`, `4 - Resources & Vault`)
- Your customized `config/workspace_paths.py` sphere registry
- A clean `.env` and `config/credentials.template.json` if you enabled Google Workspace sync

### 3. Add, Remove, or Verify Modules Anytime
Run the built-in integrity check, toggle optional modules on or off without breaking existing files, or pin a specific release tag:

```bash
python scripts/core/aiea_cli.py ops doctor
python scripts/core/aiea_cli.py modules list
python scripts/core/aiea_cli.py modules add cloud_sync
python scripts/core/aiea_cli.py modules remove traffic_light_telemetry
```

For advanced version pinning (`v1.0.0`, `v1.1.0`, `v2.0.0`) and custom adapters, see [`docs/VERSIONING_AND_CUSTOM_MODULES.md`](docs/VERSIONING_AND_CUSTOM_MODULES.md).

---

## Key Features Included

1. **The 2-Level Polish Dial**:
   - **Level 1 (Casual Default)**: Light cleanup for spoken dictation or quick notes while preserving 100% of your natural vocabulary and cadence.
   - **Level 2 (Professional & Academic)**: Clean structure and collaborative refinement where the AI quotes off-register lines and refines them with you rather than rewriting in generic robotic prose.
2. **The 3-Step Outline-to-Keyboard Authorship Loop**: Keeps the human operator as the direct author of final prose while the AI handles outlines, source pointers, and mechanical polish.
3. **Draft-Only Outreach Firewall**: Enforces draft creation only (`drafts.create`) and bans autonomous sending (`messages.send`).
4. **Skills-First Architecture (Zero-Rule-Growth Law)**: Keeps `GEMINI.md` and `AGENTS.md` under strict byte caps by storing multi-step procedures in on-demand `skills/*/SKILL.md` modules.
5. **7-Gate `ops doctor` & Traffic Light Gate**: Detects rule bloat, broken links, untracked secrets, and blocked workflow steps (`RED` / `YELLOW` / `GREEN`) before small drift turns into chaos.

Read the full architectural deep dive in [`docs/AIEA_ARCHITECTURE_BLUEPRINT.md`](docs/AIEA_ARCHITECTURE_BLUEPRINT.md).

---

## License

Released under the [MIT License](LICENSE).
