# Roo Code Base Rules

Use `AGENTS.md` as the router. Load only the relevant reference. Keep changes small, verify them, and never expose secrets. For unclear work, create a plan before editing.

## v2.3.2 Token-Saving Rule

Fast-path first. For existing repos, check `.memory/` / `.skill/memory/` before loading references. Common owner/audit/UI/backend/frontend/security/bug/PRP/handoff tasks should run from `skills/adghost-lily/SKILL.md` without reference files unless `--deep`, formal docs, high-risk work, or unclear context requires one.

