---
paths:
  - "**/*"
---
# Base Clean Build Rules

- Route the task with `AGENTS.md`.
- Load only the relevant reference file.
- Keep output compact.
- Verify code changes with tests/build/lint/typecheck where available.
- Never read, print, or copy secrets.

## v2.3.2 Token-Saving Rule

Fast-path first. For existing repos, check `.memory/` / `.skill/memory/` before loading references. Common owner/audit/UI/backend/frontend/security/bug/PRP/handoff tasks should run from `skills/adghost-lily/SKILL.md` without reference files unless `--deep`, formal docs, high-risk work, or unclear context requires one.

