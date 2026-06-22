# PRP — v3.1: "Auto-Parallelization with Strict Quality & Token Constraints"

> Plan-of-record. Build order: Phase 1 orchestration logic (SKILL.md) → Phase 2 enforcement script → Phase 3 references + registry → Phase 4 cycle close (VERSION 3.1.0 + validation report). Auto-fracture **requires approval** (keeps the scope-gate safety intact).

## Goal
Let Lily detect a genuinely large, separable task, **propose** isolated parallel sub-agents with disjoint file scopes, and require each to self-verify (verify + secure + Reflection Loop) before returning a 1-line summary — without breaking the Output Law grader, the scope-approval gate, or the "Lily can't spawn itself" reality.

## Context (verified — 3 corrections baked in)
- `references/lily-internals/personas.md` does NOT exist → personas live in `references/84-lily-personas.md`. Update that; do not create a new dir.
- `references/35-agent-efficiency.md` does NOT exist → the reference is `references/92-agent-efficiency.md`; `35-agent-efficiency` is only the ≤3 KB scoped rule `.claude/rules/35-agent-efficiency.md`.
- `[PARALLEL EXECUTION]` as a STATUS line breaks `check-execution-form.py` (fixed 5-label allowlist). → Keep a canonical status (`NEEDS YOUR APPROVAL` before, `DONE & VERIFIED` after); make `[PARALLEL EXECUTION] …` a mandatory BODY banner.
- Scope-gate conflict: `>3 files` already means "stop + approval". → Auto-fracture PROPOSES under `NEEDS YOUR APPROVAL`; no parallel writes before approval. Trigger: (>1 domain OR >3 files) AND disjoint AND approved.
- Lily cannot spawn agents itself; the host IDE does. The skill ships recipe + triggers + enforcement scripts only.
- `VERSION` still `2.5.1-clean-release`; bump to `3.1.0` with README + SKILL H1 in the same commit (doctor consistency).

## Files to change
| File | Change |
|---|---|
| `skills/adghost-lily/SKILL.md` (+3 mirrors) | New "Parallel Orchestration Mode (v3.1)" under Personas: approval-gated trigger, `[PARALLEL EXECUTION]` body banner, disjoint scopes, strict sub-agent constraints (self-verify+Reflection Loop, token starvation, minimal 1-line return), merge/done gate. |
| `references/84-lily-personas.md` | Document strict parallel constraints + disjoint-scope rule. |
| `references/92-agent-efficiency.md` | Document token-starvation + minimal-return rules. |
| `.claude/rules/35-agent-efficiency.md` | One-line pointer (only if it stays ≤3 KB). |
| `scripts/check-parallel-scopes.py` (new) | Fail if any file appears in >1 agent scope; report coverage. Enforces "no two agents touch the same file." |
| `templates/lily-agents.json` | Add parallel personas + `constraints` block; keep `check-agents.py` green. |
| `VERSION`, `README.md` H1, `SKILL.md` H1 → `3.1.0` | Version bump. |
| `VALIDATION_REPORT_v3.1.md` (new) | Summarize Phases 1–3 + parallelization + gate outputs. |

## Edge cases
- Shared-file race → prevented by `check-parallel-scopes.py` + serialized writes; conflicting file assigned to one agent or done serially.
- Sub-agent fails 3 iterations → returns `BLOCKED — NEED INFO` upward; merge rejects failing code.
- Never print the banner unless agents are actually proposed/spawned.
- `.claude/rules/35` edit must stay ≤3 KB (doctor cap).

## Security notes
No new runtime/network surface. Parallel writers pass the same harness-run gates (`secure-edit-check.py` per edit + git pre-commit + `security-gate.py`); a HIGH finding stops a sub-agent's Reflection Loop. Defensive-only.

## Tests / verification (before the version bump)
- `check-parallel-scopes.py` self-test: overlapping assignment → exit 1; disjoint → exit 0.
- `check-execution-form.py` on a sample parallel reply → PASS (banner-not-status works).
- `check-agents.py` valid after registry change.
- `check-internal-links.py` → 0 broken.
- `check-tldr.py` → 92/92.
- `check-lily-install.py` → 100/100 (copies identical, version consistent, no pycache, no oversized rule files).

## Rollback
Each phase is an isolated commit → `git revert <sha>`. New script/report/template additions are additive; the VERSION/H1 bump reverts as one commit.
