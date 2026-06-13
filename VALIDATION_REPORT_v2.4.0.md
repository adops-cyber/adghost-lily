# Validation Report — AdGhost Lily v2.4.0 Enforced Quality (Beast Mode)

## Purpose

v2.4.0 turns Lily's quality promises from instructions into enforcement: clean, debuggable, error-free builds with less token waste and structural anti-hallucination.

## Changes validated

- Enforced verification: `/lily verify` + `scripts/verify-changes.py`. Auto-detects Node (package.json scripts via npm/pnpm/yarn) and Python (ruff/flake8, mypy, pytest). Runs lint/typecheck/tests/build, prints a result table, exits non-zero on failure. Verified on a temp Node project: lint PASS + test FAIL -> exit 1; `--quick` lint-only -> exit 0.
- Enforced spec gate: `/lily gate <feature>` + `scripts/check-spec-gate.py`. Blocks implementation until `spec.md` + `plan.md` + `tasks.md` exist. Verified: missing artifacts + `--enforce` -> exit 1; no-arg report -> exit 0.
- Low-token agent execution (Minimize-Cursor-Cost method): `references/92-agent-efficiency.md` + always-on `.cursor/rules/35-agent-efficiency.mdc` and `.claude/rules/35-agent-efficiency.md`.
- Enforced anti-hallucination: Definition of Done in `SKILL.md` — no "done" without `verify-changes.py` output; unknowns marked, not invented.
- Wired into `/lily fix-one`, Code Fast-Path, and `docs/LILY_COMMANDS.md`. New commands added to the tight command table and stage router across all four `SKILL.md` copies.
- Version bumped to `2.4.0-enforced-quality` in `VERSION`, `README.md`, and all `SKILL.md` headings.

## Validation checklist

- Python compile (verify-changes, check-spec-gate): pass
- verify-changes.py functional test (Node detect, run, fail-on-fail): pass
- check-spec-gate.py enforce/exit codes: pass
- check-token-budget.py (incl. new always-on rule): pass (under cap)
- check-lily-install.py (doctor): pass (100/100, copies identical, version consistent)
- check-command-contracts.py: pass
- check-token-behavior.py: pass
- Four SKILL.md copies byte-identical: pass

## Notes / limits

- Verification runs only the checks a project actually has; a repo with no lint/test config reports "no checks" and does not block.
- Enforcement is real at the script/exit-code/CI level; in-session adherence is reinforced by `SKILL.md` rules and `/lily judge-response`.

## Release verdict

v2.4.0 is the enforced-quality release. "Error-free" and "tests pass" are now backed by `verify-changes.py` output, scope/hallucination are constrained by the spec gate and Definition of Done, and token use is cut by the agent-efficiency rules.
