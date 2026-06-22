# Command Permission Policy

<tldr>Purpose: define what Lily commands may do by default.</tldr>

Purpose: define what Lily commands may do by default.

## Permission modes

| Mode | Allowed | Requires approval |
|---|---|---|
| read-only | inspect, summarize, map | any file edit |
| diagnose-only | inspect, search memory, rank causes | applying fixes |
| plan-only | generate docs/plans | code changes |
| propose-patch | show intended diff/plan | applying patch |
| apply-approved | edit approved files | scope expansion |
| safe-auto-fix | trivial doc/format changes | logic/security/data changes |
| danger-zone | destructive or prod actions | always explicit approval |

## Command defaults

- `audit` → read-only
- `map` → read-only
- `prd`, `trd`, `flow`, `repo`, `prp` → plan-only
- `bug` → diagnose-only first
- `execute-prp` → apply-approved
- `package add` → propose-patch after verify
- `deploy`, `migration`, `security fix` → apply-approved or danger-zone

## Approval required

Require approval for:
- package installs;
- dependency upgrades;
- auth/session/security edits;
- database migrations;
- file deletes/renames;
- broad refactors;
- deploy/CI/CD changes;
- environment variable changes;
- generated code affecting many files.

## User override

If the user explicitly says `--approved`, still refuse unsafe/destructive actions unless the scope is clear and rollback is defined.
