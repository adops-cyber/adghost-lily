# Enforced Verification & Definition of Done

<tldr>Command: /lily verify</tldr>

Command: `/lily verify`

Purpose: make "error-free" provable, not claimed. The AI may not say a change is done until the project's own checks have run and the output is shown.

## Definition of Done (enforced)

A change is "done" only when ALL of these are true:

```txt
1. Spec/plan/tasks gate passed for non-trivial work (references/93).
2. The change is the smallest that satisfies the task.
3. scripts/verify-changes.py ran and its output is shown.
4. No check that ran is failing (lint, typecheck, tests, build).
5. Risks and rollback are stated for risky changes.
```

If verification did not run, the correct status is "NOT verified" - never "done".

## Wired verification

```bash
python3 scripts/verify-changes.py            # full: lint + typecheck + tests + build (whatever exists)
python3 scripts/verify-changes.py --quick    # lint + typecheck only (fast inner loop)
python3 scripts/verify-changes.py --dir path # verify another project root
```

It auto-detects the stack:

```txt
Node (package.json): runs lint, typecheck/type-check, test, build scripts that exist, via npm/pnpm/yarn.
Python (pyproject/setup.cfg/setup.py/requirements.txt): runs ruff/flake8, mypy, pytest if installed.
Nothing detected: reports "no checks" and passes (does not block).
```

Exit code is non-zero if any check that ran failed. Use it in `/lily fix-one`, `/lily execute-prp`, hooks, and CI.

## Anti-hallucination enforcement

```txt
Never claim tests pass without the verify output.
Never claim a build works without running it.
Never invent commands, scripts, packages, config keys, or APIs - verify or mark Unknown.
Never report "done" if verification did not run or did not pass.
```

`/lily judge-response` flags any response that claims success without proof. `scripts/verify-changes.py` is the proof.

## Output contract

```txt
## Verified
- lint: pass/fail/skip
- typecheck: pass/fail/skip
- tests: pass/fail/skip
- build: pass/fail/skip
## Evidence
<command output>
## Status
Verified / NOT verified
## Next
<one next step>
```
