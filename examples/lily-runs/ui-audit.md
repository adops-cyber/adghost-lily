# Example Lily Run: Ui Audit

## Input

```txt
/lily audit ui dashboard
```

## Purpose

Visual/UX/accessibility review without frontend code rewrites.

## Mode

Read-only or plan-only unless explicitly approved.

## Docs Loaded

- command router
- execution contract
- one domain-specific reference
- memory only if relevant

## Expected Output

- clear scope;
- known/assumed/unknown facts;
- concise findings or plan;
- risks;
- verification;
- next step;
- memory update only for durable facts.

## Files Changed

None unless the command is an approved execution command.

## Verification

User/agent should check that no forbidden behavior occurred.
