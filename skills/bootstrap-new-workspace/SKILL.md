---
name: bootstrap-new-workspace
description: Read when creating a new domain sphere or sibling workspace overlay that plugs into your AIEA OS.
---

# Bootstrap a New Domain Sphere

Follow this checklist whenever adding a new business unit, client engagement, or personal sphere:

1. **Create the Folder**: Add your new workspace directory cleanly (keep separate ventures isolated so RAG searches and personas never leak across domains).
2. **Add `.agents/AGENTS.md`**: Copy `templates/AGENTS.template.md`, keep it under `2,000 bytes`, define the domain persona name, allowed tools, and any strict air-gaps.
3. **Register the Sphere**: Add the folder name and path in `config/workspace_paths.py` inside `SPHERE_PATHS`.
4. **Verify Hygiene**: Run `python scripts/core/aiea_cli.py ops doctor` to confirm byte ceilings, path resolution, and `.gitignore` coverage pass cleanly.
