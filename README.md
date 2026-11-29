# AI Executive Assistant (AIEA) OS Starter

Build your own persistent, local-first **AI Executive Assistant (AIEA)** in under five minutes on top of Google Antigravity.

Traditional AI chat sessions forget your context every time you open a new window. This starter template gives you a structured, local-first operating system with:
- A **Two-Layer Hat Model** (`GEMINI.md` for global behavior + `.agents/AGENTS.md` for project-specific personas)
- A **Zero-Rule-Growth Skills System** so your AI reads complex runbooks only when needed without bloating its context window
- Built-in **Security & Authorship Guardrails** (Draft-Only Gmail firewall, local secret scanner, 3-Step Outline-to-Keyboard human authorship loop)
- **Automated Integrity Checks (`ops doctor`)** and **Traffic Light Telemetry** across your workspaces

---

## System Architecture

```mermaid
flowchart TD
    subgraph Layer_1 ["Layer 1: Global Operating System (~/.gemini/GEMINI.md)"]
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

### 2. Run the Interactive Setup Wizard
Run the setup script to name your assistant, choose your spheres, and generate your local configuration files:

```bash
python setup_aiea.py
```

The wizard creates:
- Your personalized `GEMINI.md` (and optionally installs it to `~/.gemini/GEMINI.md`)
- Your domain overlay at `.agents/AGENTS.md`
- Your clean PARA folder structure inside `vault/` (`0 - Inbox & Intake`, `1 - Projects`, `2 - Areas`, `3 - Playbooks & SOPs`, `4 - Resources & Vault`)
- Your customized `config/workspace_paths.py` sphere registry
- A clean `.env` and `config/credentials.template.json` if you want optional Google Workspace sync

### 3. Verify Everything Works
Run the built-in integrity check and view your CLI commands:

```bash
python scripts/core/aiea_cli.py ops doctor
python scripts/core/aiea_cli.py --help
```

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
