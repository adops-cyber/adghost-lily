# Execution Contracts

Purpose: make Lily execute predictably. Every serious task must use a contract before acting.

## Modes

| Mode | File edits? | Typical use |
|---|---:|---|
| `quick-answer` | No | Small explanation, no repo work |
| `read-only` | No | Audits, inspections, repo mapping |
| `plan-only` | No | PRD/TRD/PRP/architecture plans |
| `patch-proposal` | No direct apply | Show exact proposed changes first |
| `apply-after-approval` | Yes, after user approval | Feature/fix execution |
| `auto-fix-safe` | Yes, only trivial safe edits | Formatting, docs typo, non-risky cleanup |

## Required output blocks

Use this exact structure for audits, plans, bugs, builds, and handoffs:

```md
## Mode
## Scope
## Goal
## Known / Assumed / Unknown
## Files Inspected
## References Used
## Memory Used
## Findings or Plan
## Risks
## Verification
## Next Step
```

For code changes add:

```md
## Proposed Change Set
## Files to Change
## Rollback Plan
## Memory Update
```

## Known / Assumed / Unknown standard

- **Known**: confirmed from user, repo files, tests, logs, docs, or memory.
- **Assumed**: reasonable but not confirmed.
- **Unknown**: required information not available.

Never present assumptions as facts.

## Verification standard

Do not say “done” unless at least one of these is true:

- tests/lint/build/security checks were actually run;
- exact commands are provided for the user to run;
- the task is explicitly document-only.

## Reference loading limit

Default maximum: 5 reference files per task.

Recommended order:
1. command router or stage router;
2. execution contract;
3. one domain reference;
4. one safety/quality reference;
5. memory/doc map only if needed.

## Stop conditions

Stop and ask/plan instead of editing when:
- PRD/TRD/PRP is missing for a non-trivial feature;
- repo map is missing for an existing repo;
- target files are unclear;
- dependency/package is unverified;
- changes touch auth, database, deploy, secrets, or migrations without approval.
