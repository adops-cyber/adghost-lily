# Changelog


## v3.4.0 — Minimal-Diff Discipline + Anti-Slop UI

- Ingested Ponytail's "lazy senior dev" minimal-diff discipline as a core, enforced layer: `references/103-ingested-ponytail-patterns.md` (decision ladder — needs to exist? → reuse → stdlib/native → installed dep → one-liner → only then new code — plus the "lazy, not negligent" safety floor) and `scripts/check-minimal-diff.py` (overbuild blocker: a bug fix that adds >50 lines or a new utils/helpers file FAILs; features/refactors exempt). Wired into `verify-changes.py` and `secure-edit-check.py`; new "Minimal-Diff Discipline" step in the Agentic Coding Loop (`SKILL.md` ×4).
- Anti-slop UI enforcement: `scripts/check-ui-slop.py` blocks emojis-as-icons, pure #000/#FFF backgrounds, blur-less shadows, Inter/Roboto/Arial, `transition:all`, `scale(0)`, `<hr>`/`border-b` dividers, stock images, and nested same-radius corners. Rules in `references/ui-ux-design/PRO_UI_STANDARDS.md` (14-category cheat sheet). Wired into the verify + per-edit/commit gates.


## v3.3.0 — Self-Improvement Engine + Specialized Results + Ingestion

- Ingested ECC context-engineering patterns (advisory model routing, strategic compaction, continuous-learning instincts) and shadcn/improve advisor→executor planning: `references/99`–`102`, `scripts/lily-instincts.py`, and `scripts/lily-evolve.py` (read-only, approval-gated self-rewrite proposals).
- Specialized result variants (Bug → Root Cause, Refactor → Before/After, Plan → Data Flow, Audit → Score/Verdict), enforced via `check-execution-form.py --variant`.


## v3.2.0 — Zero-Command UX + Intake + Context Guard

- Plain-English auto-routing to pipelines, a Sequential Intake token gate (one highest-leverage question, never a checklist), and a context-checkpoint banner. `references/97-zero-command-ux.md`.


## v3.1.0 — Parallel Orchestration + Semantic Memory

- Approval-gated Parallel Orchestration Mode with disjoint-scope enforcement (`scripts/check-parallel-scopes.py`); semantic memory retrieval + stage-transition compression.


## v3.0.0 — Reflection Loop + Token Layer + Diagram-First

- Self-correcting Reflection Loop on gate failure, a `<tldr>` token layer across references (`scripts/check-tldr.py`), and the diagram-first Excalidraw skill.


## v2.5.1 — Security Hardening

- Enforced per-edit and pre-commit security checks (`scripts/secure-edit-check.py` + git pre-commit hook).


## v2.5.0 — Memory, Hooks, Orchestration

- File-based `.memory/`, IDE journal hooks, and the subagent orchestration registry.


## v2.4.1 — Security Enforcement

- Fixed file-upload scanner false positives: `raw_upload_saved` no longer flags a write whose path variable merely contains "file" (e.g. `fs.writeFileSync(file, JSON.stringify(...))`); it now requires a real upload signal (`req.file/files/body`, `upload`, `multipart`, `.buffer`, `multer`, `formidable`). The scanner also skips its own source and Lily's teaching/tooling dirs. Verified real dangerous writes still flag HIGH. Result: `security-gate.py --strict` is 100/100 clean on the pack.
- Added consolidated security gate: `/lily secure` + `scripts/security-gate.py`. Runs the six defensive scanners (secrets, dependencies, code patterns, auth, SSRF, file upload) and prints one owner-friendly verdict: security score, verdict, risk, blockers, next action. `--strict` exits non-zero on findings (Secrets/Auth = Critical). `references/95-security-enforcement.md`.
- Wired security into the Definition of Done: security-sensitive changes (auth, sessions, uploads, payments, public endpoints, secrets, DB, external calls) are not "done" until `/lily secure` passes or every finding is reviewed; never claim "secure" without the gate output.
- Pre-commit hook now also runs `verify-changes.py --quick`; set `LILY_APP_DIR` to enforce the full `security-gate.py --strict` on app source.
- Defensive only: the gate detects and reports risk and never outputs exploit instructions.


## v2.4.0 — Enforced Quality (Beast Mode)

- Added enforced verification: `/lily verify` + `scripts/verify-changes.py` auto-detects Node/Python and runs the project's real lint/typecheck/tests/build, exits non-zero on failure, and shows proof. Nothing is "done" without it. `references/94-enforced-verification.md`.
- Added enforced spec gate: `/lily gate <feature>` + `scripts/check-spec-gate.py` blocks implementation until spec + plan + tasks artifacts exist (`templates/TASKS.md`). `references/93-spec-task-gate.md`.
- Added low-token agent execution rules (Minimize-Cursor-Cost method): answer-first, diffs not full-file rewrites, no re-reads/re-lists, search-before-read, targeted reads for large files, scope guard (>3 files -> stop), verify-once timing. `references/92-agent-efficiency.md` + always-on `.cursor/rules/35-agent-efficiency.mdc` and `.claude/rules/35-agent-efficiency.md`.
- Enforced anti-hallucination via a Definition of Done in `SKILL.md`: no claim of passing tests/build without `verify-changes.py` output; unknowns marked, not invented.
- Wired the gate + verification into `/lily fix-one`, `/lily execute-prp`, and the Code Fast-Path. Updated all four `SKILL.md` copies and `docs/LILY_COMMANDS.md`.


## v2.3.3 — Owner & Doctor Upgrade

- Added Lily Doctor self-check: `/lily doctor`, `scripts/lily-doctor.sh`, `scripts/check-lily-install.py`, `docs/LILY_DOCTOR.md`. Scores the install /100 and prints status + next action.
- Added strict Owner Scorecard contract: `references/89-owner-mode-scorecard.md` (score, verdict, top 5, risk, cost of ignoring, next best action, fix now yes/no).
- Added Token Behavior Audit: `/lily token audit`, `references/90-token-behavior-audit.md`, `scripts/check-token-behavior.py`.
- Added Judge Response: `/lily judge-response`, `templates/RESPONSE_QUALITY_SCORECARD.md`, `prompts/judge-response-prompts.md`.
- Added Fix-One workflow: `/lily fix-one`, `references/91-fix-one-thing-workflow.md`, `templates/FIX_ONE_PLAN.md`.
- Added non-technical owner guide `docs/FOR_NON_TECHNICAL_OWNERS.md` and a No-Overwhelm rule (`--simple`/owner mode: max 5 issues, no deep theory, always one next action).
- Wired new commands into all four `SKILL.md` copies, the command router, `docs/START_HERE.md`, and `docs/LILY_COMMANDS.md`.
- Deferred to a later pass: example projects, install profiles, minimal pack, and `/lily version`.


## v2.3.2 — Zero-Reference Fast Paths

- Added explicit memory-first rule to all `SKILL.md` copies: check `.memory/` / `.skill/memory/` before loading references.
- Added zero-reference fast paths for owner audit, repo audit, UI audit, frontend audit, backend audit, security audit, bug diagnosis, PRP, handoff, and next action.
- Tightened the command table so common commands do not load references by default.
- Added compact owner/non-technical scorecard output to reduce token waste and make quality visible to non-technical users.
- References are now reserved for `--deep`, formal docs, high-risk tasks, unclear repo context, and cross-domain work.


## v1.7.0 — AI Builder Memory + Stage Flow

- Added stage prompt library for all lifecycle stages.
- Added AI builder workflow reference for Claude/Cursor/Codex/Antigravity/Copilot/Cline/Roo/Windsurf/Continue/Gemini/Aider.
- Added memory search and snapshot scripts with safer quoting/JSON handling.
- Added session memory template with docs/tests/security tracking.
- Added bug-finding protocol that references PRD/TRD/API/DB/security docs before fixes.
- Added document reference map for low-token routing.
- Replaced raw uploaded scripts with validated, safer versions.


## v1.6.0 — Memory System Upgrade

- Added three-tier AI memory system: hot/session/deep memory.
- Added memory references 60-62.
- Added memory templates for project, architecture, patterns, and bugs.
- Added safe memory scripts for init, post-commit save, and compression.
- Added memory prompts and documentation.
- Preserved fixed v1.5 security scripts; did not merge broken uploaded scanner copies.


## 1.4.0 - Security Gates

- Added staged security gate model.
- Added defensive security hardening guide.
- Added 13 specialized security references.
- Added secret, dependency, auth, SSRF, upload, and general security scanners.
- Added pre-commit security hook and GitHub Actions security gate workflow.
- Added security checklist, incident response, and dependency policy templates.
- Added AI-agent security controls for dependency hallucination and overprivileged actions.


## v1.3.0 - Repo Structure Gate

- Added repo blueprint gate before large code generation.
- Added repo structure blueprints for fullstack monorepos, frontend apps, backend APIs, SaaS dashboards, SEO/content sites, worker pipelines, and package/agent/MCP tools.
- Added stack-specific repo patterns for React/Vite, Next.js, Astro, Express/Fastify, NestJS, FastAPI, Django, Laravel, Prisma, Drizzle, raw SQL/Postgres, Docker, Cloudflare, and serverless deployment.
- Added repo structure prompts and scoped rules for Cursor, Copilot, Cline, Roo, and Continue.
- Updated clean build protocol to include repo skeleton and boundaries before code.

## 1.0.0

- Initial release.
- Added SKILL.md for Claude-style skill systems.
- Added AGENTS.md and CLAUDE.md for coding agents.
- Added Cursor rule and skill copy.
- Added Codex skill copy.
- Added reference checklists from idea to final audit.
- Added optional read-only MCP server template.

## 1.1.0 - Agent Layer Upgrade

- Reworked `AGENTS.md` into a compact always-loaded operating system.
- Added scoped Cursor rules for product, frontend, backend/API, database, security, SEO, testing, maintenance, and scaling.
- Added GitHub Copilot repository and scoped instructions.
- Added Gemini, Windsurf, and Cline compatible instruction files.
- Added Claude rule mirrors and a token-efficient `CLAUDE.md`.
- Updated `SKILL.md` to use progressive disclosure and stronger trigger description.
- Added `references/22-agent-operating-model.md` and validation script.

## v1.2.0 — Clean Agent / Anti-Hallucination Upgrade

- Added tool benchmark and failure-mode reference for AI coding tools.
- Added token-budgeting reference and token audit script.
- Added hallucination-control reference with fact labels and verification ladder.
- Added permissions/sandbox reference for autonomous agents.
- Added clean build protocol from idea to production.
- Added agent debugging protocol.
- Added adapter map for Codex, Claude Code, Cursor, Copilot, Gemini, Antigravity, Cline, Roo, Windsurf, Aider, Continue.
- Added Cline/Roo/Continue/Aider/Antigravity adapter files.
- Rewrote root `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md` to be smaller routers.
- Added validation checks for token budgets and obvious secret-like patterns.

## v1.4.1-fixed-security-scripts

- Replaced rough uploaded security scripts with fixed defensive guardrail versions.
- Fixed Python regex quoting/syntax risk in file-upload scanner.
- Hardened dependency scanner output and npm audit handling.
- Hardened pre-commit hook with safer shell behavior.
- Added security script review notes.
- Re-ran compile, shell syntax, token-budget, and agent-pack validation.

## v1.5.0 — Planning & Architecture Gates

Added a stronger planning and architecture layer based on the uploaded master planning reference:

- Added detailed PRD, TRD, flow, backend architecture, database schema, API design, CQRS/eventing, and observability references.
- Added expanded PRD/TRD/API/schema/architecture templates.
- Added example PRD/TRD/schema/API specification files.
- Added quality gates between planning stages so agents do not jump from idea directly to code.
- Added `scripts/check-planning-docs.py` to detect missing/weak planning documents before implementation.
- Updated agent routing to prefer stage-specific references and keep token usage low.

## v2.3.0 — Execution Router + Command Layer

Added execution contracts, permission policy, PRP feature execution, existing repo mapping, personas, sandbox/worktree guidance, AI quality checks, golden tests, example runs, public docs simplification, and `/lily` / `/al` command routing. Kept agent routers compact for lower token use.
