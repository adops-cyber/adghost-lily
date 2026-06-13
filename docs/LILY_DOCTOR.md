# Lily Doctor

Lily Doctor tells you whether Lily is installed correctly and working in your repo. You do not need to be technical to read the result.

## Command

```txt
/lily doctor
```

Or run it directly:

```bash
bash scripts/lily-doctor.sh
```

## What it checks

```txt
SKILL.md exists
all SKILL.md copies are identical
agent rules exist (AGENTS.md, CLAUDE.md, cursor rule)
memory templates exist
fast-path rules exist in SKILL.md
command router exists
version text is consistent (no old version left behind)
no __pycache__ / .pyc junk
no broken JSON in memory templates
no oversized rule files
```

## What you get

```txt
Lily status: Good / Needs Fix / Broken
Score: 92/100
Problems found: 2
Next action: Fix command router label
```

## How to read the result

```txt
Good       Score 90-100. Lily is installed correctly. Continue.
Needs Fix  Score 60-89. Lily works but something is off. Fix the "Next action".
Broken     Score below 60. Reinstall or fix before relying on Lily.
```

Only the single most important "Next action" is shown. Fix that one thing, then run the doctor again.

## Files

```txt
scripts/lily-doctor.sh        # wrapper: syntax checks + install check
scripts/check-lily-install.py # the scored install check
docs/LILY_DOCTOR.md           # this guide
```

## Notes

- Doctor is read-only. It never edits your project.
- The exit code is 0 only when status is `Good`, so CI can gate on it.
