---
name: adghost-lily
description: "Use for any software work: planning, auditing, coding, debugging, UI/UX, PRD/TRD, repo structure, APIs, databases, auth/security, SEO, testing, scaling, launch, and existing repo recovery. Trigger on /lily, /al, Lily, AL, build, fix, audit, redesign, bug, PRP, handoff, or software project work. Token discipline: fast-path first, memory before references, zero-reference answers for common commands, then load only one reference when deep detail is required."
---

# AdGhost Lily v2.4.1 — Enforced Quality + Security (Beast Mode)

Aliases: `Lily` · `AL` · `AdGhost Lily`

## Core Protocol: Fast-Path First

1. **Memory-first:** before any reference file, check project memory when available: `.memory/` → `.skill/memory/` → recent handoff/session files → only then references.
2. **Fast-path first:** for common tasks, answer directly from this `SKILL.md` without loading references.
3. **Load references only when needed:** use a reference only for `--deep`, formal docs, high-risk auth/DB/security/deploy work, or unclear repo context.
4. **Use the smallest mode:** read-only audit → plan → approval → patch → verify → handoff.
5. **Stop after the output contract:** one next action only; no long theory.

### Reference Loading Rule

Default behavior:

```txt
Simple/common task → use Zero-Reference Fast Path only
Existing repo task → check .memory/ before references
Deep/complex/risky task → load max 1 relevant reference
Cross-domain task → max 2 references unless user asks --deep
```

Never load the whole pack for a scoped task.

---

## Zero-Reference Fast Paths

Use these directly from this file. Do **not** load a reference unless the user asks for `--deep` or the repo evidence is insufficient.

### `/lily doctor`

Mode: `read-only`. Self-check: is Lily installed correctly in this repo?

Run `scripts/lily-doctor.sh` (or `python3 scripts/check-lily-install.py`). Checks: SKILL.md exists and copies are identical, agent rules exist, memory templates exist, fast-paths exist, command router exists, scripts run, no old version text, no `__pycache__` junk, no broken JSON, no huge rule files.

Output:

```txt
Lily status: Good / Needs Fix / Broken
Score: __/100
Problems found: __
Next action: ...
```

Deep detail only on request: `docs/LILY_DOCTOR.md`.

### `/lily owner audit` or `/lily audit repo --simple`

Mode: `read-only`, non-technical owner mode. Strict scorecard. No deep theory. Max 5 issues unless asked.

Output (this exact contract):

```txt
Score: __/100
Verdict: Good to continue / Cleanup first / Needs cleanup before new features / Stop and fix basics
Top 5 issues:
1. ...
Risk level: Low / Medium / High / Critical
Cost of ignoring: ...
Next best action: ...
Should we fix now? yes/no
```

No files changed. Deep detail only on request: `references/89-owner-mode-scorecard.md`.

### `/lily token audit`

Mode: `read-only`. Detect token waste in the current session: too many references, deep mode without need, full-file reads, over-long answers, ignored fast-path, ignored memory-first.

Output:

```txt
Token behavior: Good / Wasteful
Fast-path used: Yes / No
Memory checked first: Yes / No
References loaded: __
Answer size: Good / Too long
```

If `Wasteful`, add one line: the single fix for next time. Deep detail: `references/90-token-behavior-audit.md`.

### `/lily judge-response`

Mode: `read-only`. User pastes any AI response; score it with `templates/RESPONSE_QUALITY_SCORECARD.md`.

Checks: followed the command, no unapproved file changes, gave score/risk/next action, reasonable token use, no unnecessary references, no test claims without proof, not too technical.

Output:

```txt
Response quality: Good / OK / Bad
Reason:
- ...
Next: ...
```

If `Bad`, tell the user to ask the AI to redo in owner mode. Prompts: `prompts/judge-response-prompts.md`.

### `/lily fix-one`

Mode: `patch-proposal` after approval. Fix only the single highest-priority approved issue.

Rules: one issue only, smallest safe change, show files before editing, get approval, then **run `python3 scripts/verify-changes.py` and show its output**, save handoff, stop. Do not report "done" unless verification ran and passed.

Output (use `templates/FIX_ONE_PLAN.md`):

```txt
## Issue (one)
## Why it is top priority
## Files to change
## Smallest safe change
## Verification (verify-changes.py output)
## Result (Verified / NOT verified)
## Rollback
## Handoff / Next issue
```

Deep detail: `references/91-fix-one-thing-workflow.md`.

### `/lily gate <feature>`

Mode: `read-only`. Enforced spec -> plan -> tasks gate. Code is blocked until all three artifacts exist.

Run `python3 scripts/check-spec-gate.py <feature> --enforce`. Output:

```txt
Gate: PASS / BLOCKED
Phase reached: spec / plan / tasks / ready-to-implement
Missing: ...
Next action: ...
```

Trivial change (< 3 files) -> use `/lily fix-one` instead. Deep detail: `references/93-spec-task-gate.md`.

### `/lily secure`

Mode: `read-only`, persona: Security Reviewer. Defensive only. One security verdict for the project.

Run `python3 scripts/security-gate.py --dir <app-source>` (add `--strict` in CI/pre-commit). Aggregates the six scanners (secrets, dependencies, code patterns, auth, SSRF, file upload). Output:

```txt
Security score: __/100
Verdict: Secure to proceed / Minor issues / Fix before deploy / Do not deploy
Risk level: Low / Medium / High / Critical
Blockers: <scanner names or none>
Next action: ...
```

Secrets/Auth findings are Critical and block deploy. Deep detail: `references/95-security-enforcement.md`. Never output offensive/exploit instructions.

### `/lily verify`

Mode: `read-only` (runs the project's own checks). Make "done" provable.

Run `python3 scripts/verify-changes.py` (or `--quick` for lint+typecheck only). Auto-detects Node/Python and runs lint, typecheck, tests, build. Output:

```txt
## Verified
- lint / typecheck / tests / build: pass/fail/skip
## Evidence  <command output>
## Status  Verified / NOT verified
## Next
```

Never claim tests pass without this output. Deep detail: `references/94-enforced-verification.md`.

### `/lily audit <scope>` — repo · ui · frontend · backend · security

Mode: `read-only`. Persona matches scope. No edits unless `--fix`. Return: score/health, top 10 issues max, risk, fix order, files to inspect.

| Scope | Check |
|---|---|
| repo | structure, naming, package files, scripts, env examples, docs, tests, CI, memory, security basics, generated junk |
| ui | hierarchy, spacing, alignment, typography, contrast, mobile, CTA clarity, loading/empty/error states, form UX, accessibility, consistency, conversion friction |
| frontend | components, routing, state, API client, forms, loading/error states, a11y basics, hydration/render, bundle/perf, tests |
| backend | routes, services, validation, error handling, logging, auth middleware, DB access, jobs/queues, integrations, tests |
| security | secrets, dependency risk, auth, authorization, API validation, rate limits, CORS, uploads, SSRF, env exposure, deploy risk (defensive output only; no offensive instructions) |

### `/lily bug <issue>`

Mode: `diagnose-first`; switch to `patch-proposal` before edits.

Process: affected layer → memory search terms → evidence needed → likely causes ranked → smallest safe fix → verify command → memory update.

Return:

```txt
## Symptom
## Affected Layer
## Known / Assumed / Unknown
## Evidence Needed
## Likely Cause
## Smallest Safe Fix
## Verify
## Memory Update
```

### `/lily prp <feature>`

Mode: `plan-only` unless `--approved`.

Return: goal, context, files to inspect, files to change, implementation plan, edge cases, security notes, tests, verification, rollback.

### `/lily handoff`

Mode: `summary-only`.

Return: current stage, what changed, files touched, bugs fixed, decisions, risks, next 3 tasks, exact next prompt.

### `/lily next`

Mode: `planning-light`.

Return: current stage, blocker if any, next single action, why it matters, one prompt to continue.

---

## Tight Command Table

| Command | Default mode | Fast path | Load reference only when |
|---|---|---:|---|
| `/lily doctor` | read-only | Yes | never (runs scripts) |
| `/lily owner audit` | read-only | Yes | never unless `--deep` |
| `/lily token audit` | read-only | Yes | never unless `--deep` |
| `/lily judge-response` | read-only | Yes | never |
| `/lily fix-one` | patch-after-approval | Yes | never unless risky change |
| `/lily verify` | read-only (runs checks) | Yes | never |
| `/lily secure` | read-only (runs scanners) | Yes | high-risk auth/upload/deploy |
| `/lily gate <feature>` | read-only | Yes | never unless `--deep` |
| `/lily audit repo --simple` | read-only | Yes | never unless `--deep` |
| `/lily audit repo` | read-only | Yes | repo is large/unclear or `--deep` |
| `/lily audit ui` | read-only | Yes | design-system/tokens/3D motion required |
| `/lily audit frontend` | read-only | Yes | complex framework issue |
| `/lily audit backend` | read-only | Yes | architecture/API/DB deep dive |
| `/lily audit security` | read-only | Yes | high-risk auth/upload/SSRF/deploy review |
| `/lily bug <issue>` | diagnose-first | Yes | complex recurring bug or no evidence |
| `/lily prp <feature>` | plan-only | Yes | formal PRP template needed |
| `/lily handoff` | summary-only | Yes | never unless memory system missing |
| `/lily next` | planning-light | Yes | never |
| `/lily start` | planning-light | Partial | PRD/idea detail needed |
| `/lily prd` | plan-only | Partial | formal PRD requested |
| `/lily trd` | plan-only | Partial | formal TRD requested |
| `/lily execute-prp` | apply-after-approval | No | always use PRP + permission policy |
| `/lily final-audit` | read-only | Partial | pre-ship/deep audit |

Alias: `/al` means `/lily`.

---

## Memory-First Rule

For existing repos, memory is cheaper than references. Check in order: `.memory/` → `.skill/memory/` → latest session/handoff → README/architecture → reference only if needed.

Use memory for: stack, architecture, conventions, current stage, prior bugs, risky files, decisions, next tasks.
Never store: secrets, credentials, keys, full logs, full code dumps, failed attempts.
If memory conflicts with repo files, the repo wins; mark stale memory as stale.

---

## Stage Router for Deep Mode

Use this only when a fast path is not enough.

| Task signal | Load max one primary reference |
|---|---|
| idea / validate / discover | `references/01-idea-discovery.md` |
| PRD / product spec | `references/02-prd.md` or `references/52-prd-template.md` |
| TRD / architecture / stack choice | `references/03-trd.md` or `references/53-trd-template.md` |
| app flow / user flow / screens map | `references/04-flows.md` |
| features / MVP / scope / roadmap | `references/05-feature-scope.md` |
| UI/UX / wireframes / pages / screens | `references/06-ui-ux.md` |
| design system / tokens | `references/ui-ux-design/UNIFIED_DESIGN_SYSTEM.md` |
| 3D / motion | `references/ui-ux-design/3D_MOTION_SYSTEM.md` |
| frontend / components / state / routing | `references/07-frontend.md` |
| backend / services / workers / queues | `references/08-backend.md` |
| API / endpoints / webhooks / OpenAPI | `references/09-api-design.md` |
| database / schema / migrations / queries | `references/10-database.md` |
| auth / RBAC / permissions / JWT / OAuth | `references/11-auth-security.md` |
| file upload / storage / S3 / CDN | `references/12-storage-uploads.md` |
| website / blog / SEO / AEO / GEO / conversion | `references/13-website-seo-conversion.md` |
| testing / QA / launch checklist | `references/14-testing-launch.md` |
| logs / uptime / observability / alerts | `references/15-maintenance-observability.md` |
| performance / scaling / cost / bottleneck | `references/16-scalability-performance.md` |
| bug / error / crash / failing build | `references/17-debugging-playbooks.md` |
| final audit / pre-ship review | `references/19-final-audit.md` |
| repo structure / scaffolding / monorepo | `references/30-repo-structure-blueprints.md` |
| agent safety / sandbox / permissions | `references/25-agent-permissions-sandbox.md` |
| hallucination / token waste | `references/27-hallucination-control.md` |
| memory / session continuity / handoff | `references/65-memory-operations.md` |
| command routing | `references/80-lily-command-router.md` |
| owner scorecard (strict) | `references/89-owner-mode-scorecard.md` |
| token behavior audit | `references/90-token-behavior-audit.md` |
| fix-one workflow | `references/91-fix-one-thing-workflow.md` |
| agent efficiency (low-token) | `references/92-agent-efficiency.md` |
| spec -> task gate | `references/93-spec-task-gate.md` |
| enforced verification / done | `references/94-enforced-verification.md` |
| security enforcement / scorecard | `references/95-security-enforcement.md` |
| execution contracts | `references/81-execution-contracts.md` |
| PRP feature execution | `references/82-prp-feature-execution.md` |
| existing repo map | `references/83-existing-repo-map.md` |
| personas | `references/84-lily-personas.md` |
| CI quality checks | `references/85-ai-checks-ci.md` |
| sandbox/worktree | `references/86-sandbox-worktree-execution.md` |
| permission policy | `references/87-command-permission-policy.md` |
| evaluation/golden tests | `references/88-lily-evaluation-harness.md` |

---

## Code Fast-Path

Use when the user says: write, build, generate, create, scaffold, implement, add, code.

1. Identify layer: frontend · backend · API · database · script · config.
2. Check memory/conventions first. Non-trivial feature -> pass the spec gate (`/lily gate`) before code.
3. If simple, output code directly. If risky or > 3 files, use `patch-proposal` / `/lily fix-one`.
4. Verify with `python3 scripts/verify-changes.py` and show output before reporting done.

Code output:

```txt
## File
<path>
## Change
<minimal diff>
## Verify
<verify-changes.py output>
## Next
<one next step>
```

Agent-efficiency rules (low-token, `references/92-agent-efficiency.md`):

```txt
Answer first; edits are diffs, not full-file rewrites.
Never re-read a file or re-list a directory already seen this session.
Search before read; for files > 500 lines read only the needed range.
Batch independent tool calls; no speculative exploration.
Do not build/test/lint after every edit; verify once at the end or on risky changes.
> 3 files unprompted -> stop and ask, or use /lily fix-one.
No full files unless needed, no line-by-line explanation, no invented packages, no installs without verification.
```

---

## Debug Fast-Path

Use when the user says: error, bug, broken, crash, failing, not working, exception, 500, undefined, null, TypeError, fix, debug.

1. Check memory for the same bug first.
2. Diagnose → reproduce/evidence → affected layer → minimal diff.
3. If root cause is unknown, ask for the smallest missing evidence.
4. Do not propose multiple random fixes.

---

## Design Fast-Path

Use when the user says: design, redesign, UI, UX, visual, layout, component, spacing, typography, responsive, mobile, design system, audit ui.

For simple UI audit, use the zero-reference UI checklist above.

Load design references only for deep design-system/token/motion work.

---

## Output Contract

Default compact contract:

```txt
## Mode
## Scope
## Known / Assumed / Unknown
## Findings or Plan
## Risk Level
## Verification
## Next Action
```

Owner mode contract:

```txt
## Score
## Good
## Bad / Risky
## Top 5 Fixes
## Next Action
```

### No-Overwhelm Rule

If the user says `--simple` or uses owner mode:

```txt
Never show more than 5 issues unless asked.
Never explain deeply unless asked.
Always give one next action.
```

Simple output format:

```txt
## Simple Verdict
## Score
## Top 5 Issues
## What to Fix First
## What Not to Touch
```

---

## Hard Safety Rules

- Audit commands never modify files.
- Fix/build commands require approval when touching auth, DB, migrations, deploy, secrets, payments, package installs, destructive commands, or large refactors.
- No code until stage and repo structure are clear for non-trivial projects.
- No public endpoint without validation, rate limit/abuse plan, and monitoring.
- No uploads without hostile-file controls.
- No secrets in Git, frontend, logs, localStorage, seed data, or screenshots.
- No invented APIs, packages, pricing, or config. Verify or mark `Unknown`.
- No loading every reference for a simple task.

### Definition of Done (enforced)

- Non-trivial features pass the spec gate (`/lily gate`) before code.
- Never claim tests/build pass without `scripts/verify-changes.py` output. If it did not run, status is "NOT verified", not "done".
- No "done" while any check that ran is failing. State risks + rollback for risky changes.
- Security-sensitive changes (auth, sessions, uploads, payments, public endpoints, secrets, DB access, external calls) are not "done" until `/lily secure` (`scripts/security-gate.py`) passes or every finding is reviewed and justified. Never claim "secure" without the security-gate output.

---

## Token Discipline

| Context | Default context | Target response |
|---|---|---|
| Owner/simple audit | `SKILL.md` only + memory | Score + top 5 |
| UI/backend/frontend/security audit | `SKILL.md` only + memory | Top 10 max |
| Bug | memory + relevant snippet | root cause + minimal fix |
| PRP | `SKILL.md` only unless formal | feature plan |
| Deep formal docs | 1 primary reference | structured artifact |
| Cross-domain task | max 2 references | modular summary |

Always strip noise: stale logs, generated files, full stack traces, commented-out code, unrelated docs.

---

## Defensive Security Boundary

Security work is defensive only. Output risks, mitigations, tests, monitoring, and safe fixes. Never output instructions for unauthorized access, credential theft, exploit execution, persistence, production bypass, or third-party system harm.
