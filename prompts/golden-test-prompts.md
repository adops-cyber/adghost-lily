# Golden Test Prompts

Use these prompts to test Lily behavior in Claude, Cursor, Codex, and other builders.

## Existing repo audit

```txt
/lily audit repo
Do not modify files. Detect stack, stage, missing docs, security/test risks, memory needs, and cleanup plan.
```

## UI audit

```txt
/lily audit ui dashboard
Do not edit files. Separate UI, UX, accessibility, responsive, and conversion findings.
```

## Backend bug

```txt
/lily bug login API returns 500 after password reset
Diagnose first. Do not guess. Show files to inspect, likely causes, smallest fix, tests, and memory update.
```

## PRP

```txt
/lily prp file upload with image validation
Create executable PRP with security, tests, rollback, and package verification rules.
```
