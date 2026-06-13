# Validation Report — AdGhost Lily v2.3.3 Owner & Doctor Upgrade

## Purpose

v2.3.3 makes Lily self-checking, owner-friendly, and measurable. It adds the core 6 features without adding broad new doc surface.

## Changes validated

- Lily Doctor: `/lily doctor`, `scripts/lily-doctor.sh`, `scripts/check-lily-install.py`, `docs/LILY_DOCTOR.md`. Scores the install /100 and prints status + one next action.
- Strict Owner Scorecard: `references/89-owner-mode-scorecard.md` (score, verdict, top 5, risk, cost of ignoring, next best action, fix now yes/no).
- Token Behavior Audit: `/lily token audit`, `references/90-token-behavior-audit.md`, `scripts/check-token-behavior.py`.
- Judge Response: `/lily judge-response`, `templates/RESPONSE_QUALITY_SCORECARD.md`, `prompts/judge-response-prompts.md`.
- Fix-One workflow: `/lily fix-one`, `references/91-fix-one-thing-workflow.md`, `templates/FIX_ONE_PLAN.md`.
- Non-technical owner guide `docs/FOR_NON_TECHNICAL_OWNERS.md` and the No-Overwhelm rule.
- New commands wired into all four `SKILL.md` copies, command router, `docs/START_HERE.md`, `docs/LILY_COMMANDS.md`.
- Version bumped to `2.3.3-owner-doctor-upgrade` in `VERSION`, `README.md`, and all `SKILL.md` headings.

## Validation checklist

- Python compile (doctor + token-behavior): pass
- check-lily-install.py runs and scores: pass (100/100 on a clean tree)
- check-token-behavior.py runs: pass
- Four SKILL.md copies byte-identical: pass
- Token-budget / scoped rule sizes: pass
- Version consistency (VERSION vs README vs SKILL): pass
- Agent pack validator v2.3.3 block: added

## Out of scope (later pass)

Example projects (`examples/owner-mode/*`), install profiles (`docs/INSTALL_*.md`), minimal pack + build script, and `/lily version`.

## Release verdict

v2.3.3 is the owner & doctor release. Lily can now prove it is installed correctly, score itself for token waste and response quality, and fix one thing at a time safely.
