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
