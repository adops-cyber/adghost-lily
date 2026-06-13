# Lily Command Prompts

Use these as plain text in any AI builder. Native slash-command support is not required.

## New project

```txt
/lily start
Validate my idea before coding. Use low-token mode and show the next stage.
```

## Existing repo audit

```txt
/lily audit repo
Mode: read-only. Do not modify files. Generate repo map, detect stack/stage, list missing docs, risks, tests, security gaps, and a 10-step cleanup plan.
```

## UI audit

```txt
/lily audit ui
Mode: read-only. Audit visual hierarchy, layout, spacing, typography, contrast, responsive UX, accessibility, component consistency, empty/loading/error states, and conversion friction.
```

## Backend audit

```txt
/lily audit backend
Mode: read-only. Inspect architecture, API routes, services, validation, DB access, auth/security, logging, error handling, tests, and risks.
```

## PRP creation

```txt
/lily prp <feature-name>
Create a feature-level executable PRP. Include files to inspect/change, edge cases, tests, verification commands, rollback, and memory update.
```

## Bug investigation

```txt
/lily bug <issue>
Diagnose first. Search memory if useful. Identify affected layer, first real error, likely causes, smallest safe fix, verification commands, and bug memory update.
```

## Handoff

```txt
/lily handoff
Create a compact handoff for the next AI session: current stage, changed files, decisions, bugs, risks, next actions, commands to run.
```

## Short aliases

```txt
/al audit ui
/al bug login 500
/al prp image-upload
/al handoff
```
