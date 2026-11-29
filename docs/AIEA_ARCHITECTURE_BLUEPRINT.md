# AI Executive Assistant (AIEA) Architecture Blueprint

**Target Audience:** Founders, Operators, Researchers, and Systems Architects  
**Architecture Standard:** Local-First, Skills-Driven Executive Operating System  

---

## 1. Why Stateless Chatbots Fail

Most operators lose 10 to 25 hours a week to fragmented task switching, lost context, and repetitive formatting. Standard AI chat windows reset your working memory every session, forcing you to re-explain your standards, projects, and boundaries repeatedly.

An **AI Executive Assistant (AIEA)** fixes this by turning your workspace (whether in **Antigravity, Claude Code, Cursor, Windsurf, OpenAI Codex, or any Agent IDE**) into a persistent operating system with clear boundaries:

1. **The 80/20 Split**: You drive high-stakes decisions, relationships, and original writing (the critical 80%). Your AIEA handles formatting, file indexing, integrity checks, git backups, and pre-staging (the remaining 20% tail).
2. **Human Authorship Protection**: Your AIEA never replaces your voice. Using the **3-Step Outline-to-Keyboard Loop**, the assistant builds structured outlines and verifies citations while you write final prose, followed by guided mechanical polish.
3. **Domain Air-Gaps**: Separate ventures, client engagements, and personal areas run under distinct persona overlays so context never leaks across unrelated work.

---

## 2. The Two-Layer Hat Model & Skills-First Design

```mermaid
graph TD
    subgraph L1 ["Layer 1: Global Behavior (GEMINI.md / CLAUDE.md / AGENTS.md)"]
        R1["<b>Voice & Authorship</b><br>2-Level Polish Dial + Bullet Outreach Gate"]
        R2["<b>Safety Firewalls</b><br>Draft-Only Email + Local-Only Secrets"]
        R3["<b>Zero-Rule-Growth Law</b><br>Strict Byte Caps on Always-Loaded Files"]
    end

    subgraph L2 ["Layer 2: Workspace Personas (.agents/AGENTS.md)"]
        W1["<b>Executive HQ</b><br>Primary PM, Timeline, CRM"]
        W2["<b>Client Advisory</b><br>Scoped Tone & Deliverables"]
        W3["<b>Creative / Research</b><br>Air-Gapped Deep Focus"]
    end

    subgraph L3 ["Layer 3: On-Demand Skills & CLI"]
        S1["<b>SKILL.md Modules</b><br>Loaded only when triggered"]
        C1["<b>aiea_cli.py</b><br>ops doctor / status / git-sync"]
    end

    L1 --> W1
    L1 --> W2
    L1 --> W3
    W1 --> S1
    W1 --> C1
```

### Zero-Rule-Growth Law
Always-loaded instruction files (`GEMINI.md` and `AGENTS.md`) stay strictly capped in byte size so your agent never suffers instruction fatigue:
- Keep universal rules concise (`<= 12,000 B` for `GEMINI.md`, `<= 6,000 B` for HQ `AGENTS.md`, `<= 2,000 B` for sibling workspaces).
- Move every multi-step CLI pipeline, checklist, or domain SOP into `skills/<skill-name>/SKILL.md` and register a 1-line dispatch trigger.

---

## 3. Epistemic Modes & Communication Controls

- **Direct Action Mode**: Concrete operational requests (*"Run ops doctor," "Stage session," "Log yellow flag"*) execute immediately without fluff.
- **Co-Thinking Mode**: During strategy, architecture, or debugging, the assistant states verified facts first, flags unknowns explicitly, and explains the reasoning behind hypotheses before recommending options.
- **2-Level Polish Dial**:
  - **Level 1 (Casual Default)**: Lightly cleans spoken dictation (removes warm-up fillers and transcription typos) without flattening your cadence or vocabulary.
  - **Level 2 (Professional & Academic)**: Enforces clean structure and collaborates line-by-line on off-register phrasing without ghostwriting over your voice.

---

## 4. Security & Integrity Architecture

1. **Secret & Credential Firewall**: OAuth tokens, `.env` files, API keys, and private registries stay blocked by both `.gitignore` and `guardrails.py`. `ops doctor` audits tracked Git files continuously.
2. **Draft-Only Outreach Firewall**: Programmatic email sending stays disabled across connected accounts; integrations stage drafts for explicit human review before sending.
3. **Traffic Light Telemetry**: Every workspace maintains a lightweight `TRAFFIC_LIGHT_GATE.md` + JSON log so broken tooling (`RED`) or friction points (`YELLOW`) surface cleanly without derailing daily execution.
4. **7-Gate `ops doctor`**: Single command (`python scripts/core/aiea_cli.py ops doctor`) verifying rule byte ceilings, workspace path resolution, index link health, secret hygiene, and runtime tests.
