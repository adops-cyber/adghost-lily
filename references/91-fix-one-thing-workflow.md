# Fix-One-Thing Workflow

<tldr>Command: /lily fix-one</tldr>

Command: `/lily fix-one`

Purpose: fix only the highest-priority approved issue. This stops the AI from breaking a repo by changing 20 things at once.

## Why this exists

```txt
AI breaks repos when it fixes many things at once.
One small, verified change is safer than a big rewrite.
```

## Rules

```txt
one issue only
smallest safe change
show files before editing
get approval before editing
run verification after
save a handoff
stop
```

## Workflow

1. Pick the single top issue (from an owner audit, bug report, or the user).
2. State the issue and why it is the top priority.
3. List the exact files that would change. Do not edit yet.
4. Wait for approval. Auth, database, migrations, deploy, secrets, payments, package installs, and destructive commands always require approval.
5. Make the smallest safe change only.
6. Run `python3 scripts/verify-changes.py` and show its output. Do not report "done" unless it ran and passed (see `references/94-enforced-verification.md`).
7. Save a handoff note (what changed, how it was verified, next issue).
8. Stop. Do not start the next issue without a new `/lily fix-one`.

## Output contract

```txt
## Issue (one)
## Why it is top priority
## Files to change
## Smallest safe change
## Verification
## Result
## Rollback
## Handoff / Next issue
```

Use `templates/FIX_ONE_PLAN.md` to fill this in.

## Guardrails

- If the fix would touch more than a few files, stop and propose a PRP instead.
- If verification fails, revert (rollback) and report; do not pile on more changes.
- Never claim a test passed without showing the command and result.
