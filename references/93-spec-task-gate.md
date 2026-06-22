# Spec -> Task Gate (Enforced)

<tldr>Command: /lily gate</tldr>

Command: `/lily gate`

Purpose: stop the AI from writing code before intent is clear. This is the structural defense against hallucination and rework. Code is not allowed until the gate passes.

## The four phases

```txt
1. spec    What and why. Problem, users, scope, out-of-scope, acceptance criteria.
2. plan    How. Stack, files to touch, data/API changes, risks, rollback.
3. tasks   Ordered, small, checkable steps (templates/TASKS.md).
4. implement  Only after spec + plan + tasks exist and are approved.
```

## Gate rule (enforced)

- Implementation is blocked until `spec`, `plan`, and `tasks` artifacts all exist for the feature.
- `tasks` must contain at least one checkable item (`- [ ]`).
- Enforce with: `python3 scripts/check-spec-gate.py <feature> --enforce` (exit non-zero blocks).
- For trivial changes (one issue, < 3 files), use `/lily fix-one` instead of the full gate.

## Where artifacts live

```txt
specs/<feature>/spec.md
specs/<feature>/plan.md
specs/<feature>/tasks.md
```

(`.lily/specs/<feature>/` is also accepted.)

## Flow

```txt
/lily prd or /lily prp <feature>   -> writes spec + plan
/lily gate <feature>               -> checks artifacts, reports phase
fill specs/<feature>/tasks.md      -> ordered - [ ] steps
/lily gate <feature> --enforce     -> must pass before code
/lily execute-prp <feature>        -> implement one task at a time, verify each
```

## Output contract

```txt
Gate: PASS / BLOCKED
Phase reached: spec / plan / tasks / ready-to-implement
Missing: <artifact(s)>
Next action: <single next step>
```

## Why this reduces hallucination

The agent implements against an approved, written spec and a fixed task list instead of inventing scope mid-build. Drift and invented requirements are caught at the gate, not after the code is wrong.
