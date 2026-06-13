---
description: Always-on lifecycle engineering rules: stage routing, token discipline, security gates, and output contract.
alwaysApply: true
---

# Core AI Engineering Rules

Keep context lean. Load only the relevant reference/checklist for the current task.

Before acting, classify the task stage: idea, PRD, TRD, flow, feature scope, UI/UX, frontend, backend, API, database, auth/security, storage/upload, SEO, testing, launch, maintenance, scaling, debugging, or audit.

Always enforce:
- no secrets in Git/frontend/logs;
- backend validates inputs and owns sensitive logic;
- auth is not authorization;
- public endpoints need validation, rate limits, abuse controls, monitoring;
- file uploads are hostile;
- DB changes need constraints, indexes, migration, rollback thinking;
- every meaningful change needs tests/verification.

Response format for non-trivial work:
1. stage
2. assumptions
3. plan
4. risks/security
5. tests/verification
6. next step

## v2.3.2 Token-Saving Rule

Fast-path first. For existing repos, check `.memory/` / `.skill/memory/` before loading references. Common owner/audit/UI/backend/frontend/security/bug/PRP/handoff tasks should run from `skills/adghost-lily/SKILL.md` without reference files unless `--deep`, formal docs, high-risk work, or unclear context requires one.

