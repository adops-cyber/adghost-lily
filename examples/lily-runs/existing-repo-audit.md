# Example Lily Run: Existing Repo Audit

## Input

```txt
/lily audit repo
```

## Purpose

Read-only repo map and gap report for an existing project.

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
