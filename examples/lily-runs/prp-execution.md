# Example Lily Run: Prp Execution

## Input

```txt
/lily prp image-upload then /lily execute-prp image-upload --approved
```

## Purpose

Feature-level executable plan and safe execution.

## Mode

Read-only or plan-only unless explicitly approved.

## Docs Loaded

- command router
- execution contract
- one domain-specific reference
- memory only if relevant

## Expected Output (Lily Result Structure)

- status line first (read-only audit: DONE & VERIFIED if checks ran, else DONE — NOT VERIFIED);
- Sure / Guessing / Don't know — never sell guesses as facts;
- Proof it works with real check output, or state no check ran — not verified;
- full-audit variant for audits: Score · Verdict · Found grouped by severity · Fix first · Don't touch;
- one Next — one thing (not a menu);
- append one memory line internally (no secrets).

## Files Changed

None unless the command is an approved execution command.

## Verification

User/agent should check that no forbidden behavior occurred.
