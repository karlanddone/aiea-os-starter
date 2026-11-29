---
name: executive-cadence-and-ksops
description: Read before planning weekly time blocks, auditing recurring tasks for delegation, or documenting SOPs with the 5C3T standard.
---

# Executive Cadence & KSOP Playbook

## 1. Task Buy-Back Audit (Weekly)
Whenever the operator logs or completes a recurring administrative task, evaluate it on two axes:
1. **Energy Impact**: Does it drain baseline focus or generate momentum?
2. **Delegation Potential**: Can it be automated with a script or documented so another human or AI executes it cleanly?

## 2. 5C3T Standard Operating Procedure Format
Every documented SOP inside `vault/3 - Playbooks & SOPs/` follows five lightweight sections:
1. **Context & Trigger**: When this workflow runs and who owns it.
2. **Checklist (Ordered Steps)**: Deterministic actions with zero ambiguity.
3. **Tools & Constraints**: Exact scripts, URLs, and safety boundaries.
4. **Verification Gate**: What observable output confirms success.
5. **Time & Tier Target**: Estimated duration and whether an AI, contractor, or operator owns it.

## 3. Shutdown Discipline ("Job Done, Day Done")
When the primary milestone for the day passes verification, close the session cleanly via `python scripts/core/aiea_cli.py ops close-session` instead of pulling extra backlog items into recovery hours.
