# Validation Report — v3.2.0 "Zero-Command UX + Intake + Context Guard"

Date: 2026-06-23 · Status: **PASS** (install check 100/100; size cap held; grader + journal enforcement proven live).

This release lands the full v3.2.0 cycle as **progressive disclosure**: SKILL.md stays a lean router, all heavy logic lives in one new reference, and two scripts turn the new behaviors into enforced gates. The whole point is token savings — route right, build the right thing once, and hand off to a fresh chat before context bloats.

## Critical constraint — SKILL.md did not grow

| Metric | Before this cycle | After | Result |
|---|---|---|---|
| `skills/adghost-lily/SKILL.md` | 48,426 bytes | **48,262 bytes** | **−164 bytes (under cap)** |

Achieved by **moving** the v3.2 inline "Step 0 Sequential Intake" detail out of SKILL.md into `references/97-zero-command-ux.md` and leaving only a one-line pointer + a ≤15-line router section. Net: a new feature shipped while the skill file shrank.

## What shipped

| Phase | File | Change |
|---|---|---|
| 1 | `references/97-zero-command-ux.md` *(new)* | `<tldr>` + **Zero-Command Matrix** (plain English → pipeline), **Sequential Intake** rules + Fast-Path Bypass, **Universal Context Guard** banner. The heavy logic, loaded on demand. |
| 2 | `skills/adghost-lily/SKILL.md` (+3 mirrors) | Compressed Step 0 to a pointer; added lean **"Zero-Command Auto-Routing & Intake"** section (states behavior, points to ref 97 — no matrices inline); added 1 Stage-Router row; H1 re-themed. |
| 3 | `scripts/check-execution-form.py` | New `--require-intake` flag **+ conservative auto-detect** (PRP contract shape / `Path: PRP`). A feature/PRP reply missing `[INTAKE]` → `FAIL: Missing Sequential Intake`. |
| 4 | `scripts/lily-journal.py` | `CONTEXT_WARN_LINES=150`; injects `[SYSTEM: CONTEXT LIMIT WARNING]` (journal + stderr), idempotent per crossing, fail-open preserved. |
| 5 | `README.md` + SKILL.md H1 (×4) | Re-themed to **"v3.2.0 — Zero-Command UX + Intake + Context Guard"**; all 4 SKILL copies kept byte-identical. |
| — | `VERSION` | Already `3.2.0`. |

## Design rulings (approved by the owner)

- **`references/97`, not `95`.** The brief's `references/95-zero-command-ux.md` would have overwritten the existing `95-security-enforcement.md`; `95`/`96` are taken, so the file landed at the next free slot, **97**.
- **Grader enforcement is flag-gated + conservative auto-detect.** The grader only ever sees the AI reply, never the user prompt, so "complex feature" is inferred from the reply's PRP contract shape (or forced with `--require-intake`). Ordinary bug/answer replies don't match, so existing golden fixtures stay green.

## Verification (gate outputs)

- `python scripts/check-lily-install.py` → **Good, 100/100, 0 problems** (SKILL copies identical, version text consistent at v3.2.0, internal links OK incl. ref 97, golden tests pass, no oversized rule files).
- **Size cap:** `(Get-Item SKILL.md).Length` = **48,262 ≤ 48,426**. All 4 SKILL.md copies → **1 distinct SHA-256** (byte-identical).
- **Grader (intake enforcement):**
  - Feature/PRP reply **without** `[INTAKE]` → **FAIL**, `Violations: Missing Sequential Intake`.
  - Same reply **with** `[INTAKE]` → **PASS** (100/100, no violations).
  - Ordinary reply + `--require-intake` → **FAIL: Missing Sequential Intake** (flag path proven).
- **Journal (context guard):** seeded a 161-line journal → run 1 injected exactly **1** `[SYSTEM: CONTEXT LIMIT WARNING]`; run 2 stayed at **1** (idempotent). Real journal backed up and restored (306 lines) — no pollution.

## Known repo hygiene note (pre-existing, not introduced here)

`scripts/` still contains accidental recursively-nested `scripts/scripts/…` install artifacts (untracked, in `git status`). Outside the canonical paths the install check validates; not touched by this cycle. Recommend deleting before commit.

## Rollback

`git revert` the cycle. All changes are additive (one new reference + a leaner SKILL.md + two opt-in/idempotent script gates + version/theme bump); reverting restores v3.1.0 behavior with no migration. New reference and script branches are isolated and individually revertable.
