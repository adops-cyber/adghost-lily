# Validation Report — v3.1.0 "Cognitive Flywheel + Parallel Orchestration"

Date: 2026-06-23 · Status: **PASS** (all install checks + internal links green).

This release lands the v3.0 Cognitive Flywheel work and the v3.1 Auto-Parallelization layer, then bumps `VERSION` to `3.1.0`. All changes are additive; each phase is an isolated commit (revertable).

## What shipped

### v3.0 — Cognitive Flywheel
| Phase | Commit | Summary |
|---|---|---|
| 1a Reflection Loop | `de955ae` | Self-correct on gate failure: root cause → 2 options → apply leaner → re-run failed gate, max 3 iterations; can't expand scope into auth/DB/deploy without approval; HIGH security finding stops it; falls back to `BLOCKED — NEED INFO`. |
| 1b `<tldr>` token layer | `65c3a39` | Grounded `<tldr>` block on all 89 references + 3 design files; `scripts/check-tldr.py` (lint / `--fix`); Low-Budget Mode. |
| 2 Excalidraw skill | `b1107da` | `skills/excalidraw/SKILL.md` diagram-first; visual-model sections in PRD/TRD; Stage Router mapping. |

### v3.1 — Semantic Memory + Auto-Parallelization
| Phase | Commit | Summary |
|---|---|---|
| Semantic memory | `fc4f378` | Grep-targeted `.memory` retrieval on task-start; stage-transition marker in `lily-journal.py` + model-side 5-bullet compression on task-end (fixed a stdin-hang in the manual path). |
| Parallel Orchestration (logic) | `1801318` | Approval-gated auto-fracture; `[PARALLEL EXECUTION]` body banner (not a status label); strict sub-agent constraints (self-verify + Reflection Loop, token starvation, minimal return). |
| Disjoint-scope enforcement | `6e8f110` | `scripts/check-parallel-scopes.py` — fails if any file is owned by >1 agent (case-insensitive); `--selftest`; wired into SKILL.md + toolchain. |
| References + registry | `2ae62a1` | Constraints documented in `references/84-lily-personas.md` + `references/92-agent-efficiency.md`; `templates/lily-agents.json` gains `build-isolated-scope`, `parallel-fractured-build`, and `parallel_constraints`. |

## Design corrections made vs the original briefs (verified against the repo)
- `references/lily-internals/personas.md` does not exist → used `references/84-lily-personas.md`.
- `references/35-agent-efficiency.md` does not exist → used `references/92-agent-efficiency.md`.
- `[PARALLEL EXECUTION]` as a *status line* would fail `check-execution-form.py` (fixed 5-label allowlist) → made it a mandatory **body banner**; status stays canonical.
- `>3 files ⇒ auto-spawn` would bypass the scope gate → auto-fracture **proposes under `NEEDS YOUR APPROVAL`**; no parallel writes before approval.
- Mass reference-splitting / `deep-cache/` move from the v3.0 directive were **dropped** (would break 129 cross-links and save nothing on the zero-reference common path).

## Verification (gate outputs)
- `python scripts/check-lily-install.py` → **Good, 100/100, 0 problems** (SKILL copies identical, version text consistent at v3.1.0, no `__pycache__`, no oversized rule files).
- `python scripts/check-internal-links.py` → **Internal links OK**.
- `python scripts/check-tldr.py` → **92/92** references carry a valid `<tldr>`.
- `python scripts/check-agents.py` → **OK** (12 personas, 9 subagents, 3 orchestrations); the "no parallel writers in fan_out" invariant is intact.
- `python scripts/check-parallel-scopes.py --selftest` → disjoint clean + overlap/case-collision caught; file-arg disjoint → exit 0, overlap → exit 1.
- `python scripts/check-execution-form.py <sample parallel reply>` → **PASS 100/100** (banner-in-body + canonical status).
- Reflection Loop proven live against a real failing `tsc` gate (`mcp/`): FAIL → 1-iteration fix → PASS, then cleaned up.

## Rollback
`git revert <commit>` per phase. The `VERSION`/H1 bump reverts as one commit. New scripts/skills/templates are additive.
