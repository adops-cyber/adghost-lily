# PRP — AdGhost Lily v3.0 "Cognitive Flywheel" (corrected, phased)

> Status: plan-of-record. Phase 1 = reflection loop + `<tldr>` token layer. Phase 2 = Excalidraw. Phase 3 = semantic memory (optional).

## Goal
Add the high-value v3.0 behaviors **without** link-breaking churn. Land two priorities first — a **low-budget `<tldr>` token layer** across references and a **reflection (self-correct) loop** on gate failure — then optionally Excalidraw + semantic memory.

## Context / what's true today (measured, not assumed)
- **89** reference files, median **≈474 tokens**, **22** over ~500, **129** cross-file links.
- References are already lazy-loaded: common path = **0** refs, deep path = **1–2**. Per-file size only costs tokens *when loaded*.
- Output Law, Agentic Coding Loop, orchestration loop-back, and the Stage Router live in `skills/adghost-lily/SKILL.md`, mirrored byte-identical to `.cursor/.codex/.claude` skill copies.

### Explicitly dropped from the original v3.0 directive (cost more than they save)
- Mass file-splitting (would break the 129 cross-links, explode file count, save nothing on the zero-ref common path).
- The `references/deep-cache/` move (pure churn; those files are already loaded only on explicit security work).
- Regex section-routing (brittle; headings drift).
- LLM summarization inside `lily-journal.py` (the hook is a harness-run Python script with no model access; summarization is a model-side step).

## Files to change — by phase

### Phase 1 — Priorities (`tldr` layer + reflection loop)
| File | Change | Risk |
|---|---|---|
| All `references/*.md` + `ui-ux-design/*.md` | Prepend a `<tldr>…</tldr>` block (≤3 lines, core rule). Additive only — no splitting, no moving. | Low |
| `references/00-index.md` | Document the `<tldr>` convention + low-budget mode. | Low |
| `skills/adghost-lily/SKILL.md` | (a) Low-Budget Mode in Reference Loading Rule. (b) Reflection Loop in the Agentic Coding Loop. | Med |
| `.cursor/.codex/.claude` SKILL copies | Mirror byte-identical. | Med |
| `scripts/check-tldr.py` (new) | Lint every reference for a valid `<tldr>`; wire into `lily-doctor`. | Low |

### Phase 2 — Excalidraw ("Other" priority, confirmed)
| File | Change |
|---|---|
| `skills/excalidraw/SKILL.md` (new) | Diagram-first skill: emit Excalidraw JSON for data flows / state machines / component trees. |
| `templates/PRD.md`, `templates/TRD.md` | Optional "Visual model" section with an embedded Excalidraw block. |
| `skills/adghost-lily/SKILL.md` Stage Router | Map architecture/UI stages → excalidraw skill. |

### Phase 3 — Semantic memory (optional)
| File | Change |
|---|---|
| `SKILL.md` Memory-First Boot | grep-targeted retrieval: search `.memory/` for stage keywords, read matching lines before full `hot-memory.md`. |
| `SKILL.md` task-end + `scripts/lily-journal.py` | Hook records a `STAGE-TRANSITION` marker (Python); the **model** compresses `session-journal.md` → 5-bullet summary into `hot-memory.md`. Trigger (hook) split from summarization (model). |

## Edge cases
- SKILL.md + 3 mirrors must stay byte-identical → edit canonical, copy, then `check-lily-install.py`.
- `<tldr>` is prepended, not inserted mid-file → file-level links (129) stay valid; verify with `check-internal-links.py`.
- Reflection loop respects the scope gate — auto-retry only the same approved change, cap 3, then `BLOCKED — NEED INFO`. Never silently expands to auth/DB/deploy.
- Excalidraw output is large JSON — keep in templates/artifacts, never inline in a normal reply.

## Security notes
- No new runtime surface. `check-tldr.py` is read-only. Reflection loop still gates through `security-gate.py`/`secure-edit-check.py`; a HIGH finding still stops it (can't "fix past" a blocker).

## Tests / verification
- `python scripts/check-internal-links.py` → 0 broken before and after.
- `python scripts/check-lily-install.py` → copies identical, no version drift.
- `python scripts/check-tldr.py` → all references have a valid `<tldr>`.
- `python scripts/check-execution-form.py` on a sample reply → reflection-loop output still PASSes Output Law.
- Bump `VERSION` → `3.0.0` and add `VALIDATION_REPORT_v3.0.md` only after the above pass.

## Rollback
Each phase is an isolated commit. `git revert <sha>` per phase. The `<tldr>` additions, new skill, and new script are additive — reverting restores v2.5.1 exactly.
