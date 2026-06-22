# Sandbox and Worktree Execution

<tldr>Purpose: prevent AI builders from damaging a working repo.</tldr>

Purpose: prevent AI builders from damaging a working repo.

## When to use a branch/worktree

Use isolation for:
- auth/security changes;
- database migrations;
- dependency upgrades;
- large refactors;
- production config/deploy changes;
- generated file restructures;
- bug fixes without clear root cause.

## Safe workflow

```txt
snapshot memory → create branch/worktree → apply change → run checks → save handoff → merge after review
```

## Worktree naming

```txt
lily/<task-type>-<short-target>
```

Examples:

```txt
lily/bug-login-500
lily/prp-image-upload
lily/audit-ui-dashboard
```

## Never do without approval

- destructive commands;
- database resets;
- deleting files;
- rewriting history;
- changing production deploy config;
- changing secrets or `.env` values.

## Rollback requirements

Every risky PRP must include:
- files changed;
- commands run;
- rollback command or Git strategy;
- migration rollback note if applicable.
