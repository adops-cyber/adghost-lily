# Reference Index

<tldr>Use these files as progressive disclosure.</tldr>

Use these files as progressive disclosure. Load only the file needed for the user’s current stage.

> **`<tldr>` convention (v3.0 token layer).** Every reference begins (right after its H1) with a one-line `<tldr>…</tldr>` holding the core rule. In **low-budget mode**, read only the `<tldr>` blocks (`grep -h "<tldr>" references/*.md`) to pick the right file, then load that file in full. Lint with `python scripts/check-tldr.py`; seed missing blocks with `--fix`.

| Stage | File |
|---|---|
| Idea | `01-idea-discovery.md` |
| PRD | `02-prd.md` |
| TRD | `03-trd.md` |
| Flows | `04-flows.md` |
| Feature scope | `05-feature-scope.md` |
| UI/UX | `06-ui-ux.md` |
| Frontend | `07-frontend.md` |
| Backend | `08-backend.md` |
| API | `09-api-design.md` |
| Database | `10-database.md` |
| Auth/security | `11-auth-security.md` |
| Uploads/storage | `12-storage-uploads.md` |
| Website/SEO | `13-website-seo-conversion.md` |
| Testing/launch | `14-testing-launch.md` |
| Maintenance | `15-maintenance-observability.md` |
| Scaling | `16-scalability-performance.md` |
| Debugging | `17-debugging-playbooks.md` |
| Security abuse review | `18-defensive-attacker-review.md` |
| Final audit | `19-final-audit.md` |
| Stack matrix | `20-tech-stack-matrix.md` |
| Prompts | `21-prompt-library.md` |

- `23-agent-tool-flaws.md` — benchmark AI coding tools, failure modes, and mitigation patterns.
- `24-token-budgeting.md` — reduce context waste with progressive disclosure and compact responses.
- `25-agent-permissions-sandbox.md` — safe permissions, command approval, and prompt-injection controls.
- `26-clean-build-protocol.md` — strict end-to-end build order from idea to production.
- `27-hallucination-control.md` — fact labeling, pre-edit checks, and no-fake-success verification.
- `28-agent-debugging-protocol.md` — systematic debugging for builds, APIs, DB, auth, deploys, workers.
- `29-agent-adapters.md` — adapter map for Codex, Claude Code, Cursor, Copilot, Gemini, Antigravity, Cline, Roo, Windsurf, Aider, Continue.

- `30-repo-structure-blueprints.md` — choose monorepo/single repo and generate clean starting structure.
- `31-stack-specific-repo-patterns.md` — stack-specific folder patterns for frontend, backend, DB, infra, and debugging.


## v1.4 Security Gate References

- `32-security-gate-model.md` — staged no-deploy security gates
- `38-security-hardening-guide.md` — master defensive hardening guide
- `39-authentication-security.md` through `51-monitoring-detection.md` — specialized security domain checklists

## Planning & Architecture Deep-Dive

- `52-prd-template.md` — detailed PRD template and PRD quality gate.
- `53-trd-template.md` — detailed TRD, ADR, architecture, deployment, and recovery template.
- `54-user-flow-guide.md` — user flow, screen flow, API/system flow, error flow, state machine, and notification flow.
- `55-backend-architecture.md` — backend architecture patterns, boundaries, async jobs, idempotency, reliability.
- `56-database-schema-guide.md` — schema principles, constraints, indexes, multi-tenancy, migration/backup gates.
- `57-api-design-guide.md` — REST/API design, error format, pagination, rate limits, OpenAPI gate.
- `58-cqrs-event-sourcing.md` — advanced patterns and when not to use them.
- `59-monitoring-observability.md` — logs, metrics, traces, deployment, recovery, launch gates.


## v2.1 audited-complete additions
- `68-anti-hallucination-protocol-v2.md` — package/API/file/env verification before use.
- `69-ai-debugging-protocol-v2.md` — debugging decision tree and memory-backed bug workflow.
- `70-change-tracking-file-registry.md` — file registry, shadow index, impact analysis, session handoff.
- `71-token-budget-v2.md` — stage-level token budgets and progressive disclosure.
- `72-quality-gates-v2.md` — syntax, lint, type, test, security, performance, accessibility gates.
- `73-security-gates-v2.md` — secret, auth, authorization, input, API, DB, dependency, upload, SSRF, monitoring gates.
- `74-memory-system-v2.md` — hot/session/deep memory with pruning and search rules.
- `75-stage-router-20-stage.md` — 20-stage lifecycle router.
- `76-universal-coding-conventions.md` — naming, file structure, error handling, TypeScript, tests, accessibility, git.
- `ui-ux-design/UNIFIED_DESIGN_SYSTEM.md` — scoped UI/UX design system; load only for design/UI tasks.
- `ui-ux-design/3D_MOTION_SYSTEM.md` — scoped 3D/motion system; load only for 3D/motion tasks.
