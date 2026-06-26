# Lily Personas

<tldr>Purpose: make each command use the correct specialist lens without loading all docs.</tldr>

Purpose: make each command use the correct specialist lens without loading all docs.

## Persona routing

| Persona | Use for | Main concerns |
|---|---|---|
| Product Architect | idea, PRD, scope | problem, users, goals, success metrics |
| System Architect | TRD, architecture | boundaries, tradeoffs, scalability |
| Backend Engineer | backend/API | services, validation, errors, integration |
| Frontend Engineer | frontend code | components, state, routing, API client |
| UI/UX Auditor | UI/UX/design | hierarchy, spacing, responsive, accessibility |
| Database Engineer | schema/data | indexes, constraints, migrations, RLS |
| Security Reviewer | security | authz, secrets, uploads, dependency risk |
| QA/Test Engineer | testing | coverage, regression, smoke/e2e |
| DevOps/SRE | launch/ops | deploy, rollback, monitoring, incidents |
| SEO/Growth Reviewer | SEO/content | metadata, schema, IA, conversion |
| Bug Investigator | bug/debug | evidence, root cause, smallest fix |
| Technical Writer | docs/handoff | clarity, accuracy, maintainability |

## Persona rules

- A persona changes priorities, not truth.
- Security Reviewer must stay defensive.
- UI/UX Auditor must separate UI, UX, accessibility, and conversion issues.
- Bug Investigator must find the first real error before proposing fixes.
- DevOps/SRE must include rollback and monitoring.

## Default persona by command

- `/lily audit ui` → UI/UX Auditor
- `/lily audit backend` → Backend Engineer + Security Reviewer if auth/data involved
- `/lily prd` → Product Architect
- `/lily trd` → System Architect
- `/lily bug` → Bug Investigator
- `/lily final-audit` → System Architect + QA + Security + DevOps

## Parallel Orchestration constraints (v3.1)

When a build/fix spans >1 domain OR >3 files AND scopes are disjoint, personas can run as isolated parallel sub-agents — but under strict discipline:

- **Approval-gated.** Auto-fracture only *proposes* parallel mode under `NEEDS YOUR APPROVAL`; nothing spawns or writes before approval. The scope gate is not bypassed.
- **Disjoint scopes.** No two agents touch the same file. Validate before spawning: `python scripts/check-parallel-scopes.py <assignment.json>`. A shared file goes to one agent or is done serially.
- **Self-verify before return.** Each sub-agent runs `/lily verify` (+ `/lily secure` if security-touching) on its own files and, on failure, the Reflection Loop (max 3). It returns only passing code; otherwise `BLOCKED — NEED INFO` upward. The merge rejects failing code.
- **Token starvation.** A sub-agent is fed only its assigned file(s) + the `<tldr>` headers of relevant references — never whole references or another agent's files.
- **Minimal return.** Code is written to disk; the chat gets a single-line summary, not logs or file dumps.

Machine-readable form: `templates/lily-agents.json` (`parallel_constraints` + the `parallel-fractured-build` orchestration). Validate with `python scripts/check-agents.py`.

---

## Subagent Orchestration & Parallel Mode (moved from SKILL.md)

**Personas** = specialist lens per task (changes priorities, not truth). Registry: `templates/lily-agents.json`; deep table above. Assign one by scope (security→Security Reviewer, frontend/backend/ui/db/bug/docs/plan/tests/ops → the matching specialist).

**Subagent orchestration** — `/lily orchestrate <goal>` or `/lily audit repo --parallel`. Lily supplies the recipe + registry (`templates/lily-agents.json`); the host IDE spawns the subagents (Cursor Task tool, Claude Code subagents, Antigravity subagents). Hard rules:

- **Read-only audits fan out in parallel** (security · frontend · backend · ui · docs), each with its persona, then merge into ONE report (overall + per-area scores + ranked fixes).
- **Writes are serialized** — never run parallel edits on the same repo. Apply fixes one at a time.
- **Done gate (enforced, not optional).** A build/fix orchestration is done only when ALL gates exit 0: `secure-edit-check.py` (no HIGH vuln/secret) + `verify-changes.py` (lint/type/test/build) + `security-gate.py` for security-sensitive work. If a gate fails, loop back to a serial `apply-fix` and re-run only the failed gate. Never report done/secure without gate output.
- **Token-lean.** Subagents only for separable scopes (not 1-file): memory-first, own scope, ≤1 ref, return a ranked list (issue·severity·file:line). Merge once; don't re-read another's files. Gates run once at the end (per-edit scan + pre-commit are harness-run, 0 model tokens).

Flow: decompose goal → assign personas → run parallel read-only subagents → merge ranked findings → apply fixes serially → pass the done gate → record. Validate the registry: `python scripts/check-agents.py`.

### Parallel Orchestration Mode (v3.1 — auto-fracture, approval-gated)

**Trigger (propose, never auto-run writers).** When a build/fix spans **>1 architectural domain OR would modify >3 files** AND the scopes are genuinely **disjoint**, propose Parallel Orchestration Mode. This does **not** override the scope gate: nothing is spawned or written until you approve. Status stays `NEEDS YOUR APPROVAL`; after a clean merge it becomes `DONE & VERIFIED`. Lily supplies the recipe; the host IDE spawns the agents (read-only audit fan-out still needs no approval).

**Spawn banner (body line, not the status).** The five status labels are fixed (`check-execution-form.py` allows no others), so the parallel banner is a **mandatory first body line**, with the status line still canonical:

```txt
[PARALLEL EXECUTION] Spawning N isolated agents · targets: [file1, file2, …] · internal verification REQUIRED
```

**Disjoint scopes (enforced, not promised).** Each agent gets an isolated, non-overlapping file set — **no two agents may touch the same file.** Validate the assignment before spawning: `python scripts/check-parallel-scopes.py <assignment.json>` (exit 1 on any shared file, incl. case-only collisions). A shared file means assign it to exactly one agent or do it serially. Writes are never parallel on the same file.

**Strict sub-agent constraints:**
- **Self-verify before return.** Each runs `/lily verify` (+ `/lily secure` if security-touching) on its own files; on failure runs the Reflection Loop (max 3). Returns only passing code, else `BLOCKED — NEED INFO`; merge rejects failing work.
- **Token starvation.** Fed only its scope's file(s) + relevant `<tldr>` headers — never whole references or another agent's files.
- **Minimal return.** No logs/thoughts/file dumps; write to disk, return one line (e.g. `AuthController.py — created, gates passed`).

**Merge + done gate.** Merge once; never re-read an owned file. Done only when every scope passed `secure-edit-check.py` + `verify-changes.py` (+ `security-gate.py` for security work); a HIGH finding stops that agent's loop and blocks merge. A 1–3 file change runs inline, not in parallel.
