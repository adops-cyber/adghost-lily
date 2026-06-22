# PRP Feature Execution

<tldr>Purpose: bridge the gap between project-level PRD/TRD and reliable feature-level AI coding.</tldr>

Purpose: bridge the gap between project-level PRD/TRD and reliable feature-level AI coding.

PRP means **Product Requirement Plan**: a compact executable feature spec with context, files, steps, tests, and rollback.

## Workflow

```txt
INITIAL.md → generate PRP.md → review/approve → execute PRP → verify → memory update → handoff
```

## When to use PRP

Use PRP for:
- any feature touching more than 2 files;
- auth, payments, uploads, database, API, background jobs;
- fixes with unclear root cause;
- UI redesigns with multiple screens/components;
- existing repos where architecture is not fully known.

Skip PRP only for tiny isolated tasks.

## PRP creation steps

1. Read user request.
2. Inspect repo map if repo exists.
3. Search memory for related decisions/bugs if relevant.
4. Identify files to inspect/change.
5. Create PRP with acceptance criteria and tests.
6. Mark unknowns clearly.
7. Wait for approval before execution if changes are risky.

## PRP execution steps

1. Re-read approved PRP.
2. Confirm mode and permissions.
3. Create branch/worktree for risky changes.
4. Apply smallest coherent change set.
5. Run verification commands.
6. Record result and update memory.
7. Save handoff.

## PRP quality rules

A good PRP includes:
- exact user goal;
- current behavior;
- desired behavior;
- relevant files;
- implementation steps;
- edge cases;
- security notes;
- test plan;
- verification commands;
- rollback plan.

A bad PRP:
- says “implement feature” without files;
- has no tests;
- invents dependencies;
- ignores existing patterns;
- mixes too many unrelated changes.
