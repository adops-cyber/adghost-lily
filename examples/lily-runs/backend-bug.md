# Example Lily Run: Backend Bug

## Input

```txt
/lily bug login 500
```

## Purpose

Diagnose-first backend/auth bug workflow.

## Mode

Read-only or plan-only unless explicitly approved.

## Docs Loaded

- command router
- execution contract
- one domain-specific reference
- memory only if relevant

## Expected Output (Lily Result Structure — bug variant)

- status line first;
- Symptom · Where it is (layer/file) · Sure/Guessing/Don't know · Smallest fix · Proof it works · Next — one thing;
- never claim fix verified without Proof output;
- append one memory line internally (no secrets).

## Files Changed

None unless the command is an approved execution command.

## Verification

User/agent should check that no forbidden behavior occurred.
