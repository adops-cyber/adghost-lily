# Memory Agent Rules

<tldr>Before using memory, the agent must classify it:</tldr>

## Required Behavior

Before using memory, the agent must classify it:

```txt
Memory status: current / stale / conflicting / missing
```

## Session Start Protocol

1. Read `.skill/stage-router.md` if present.
2. Read `.skill/memory/CLAUDE.md` if present.
3. Read `.skill/memory/sessions/current.json` only if continuing active work.
4. Do not load deep memory unless the task requires it.

## Session End Protocol

At the end of meaningful work, update session memory with:

- what changed
- files touched
- tests run
- unresolved blockers
- next step

Do not claim memory was saved unless the file was actually written.

## Conflict Protocol

If memory conflicts with repo state:

1. Trust repository files over memory.
2. Mark memory as stale.
3. Suggest memory patch.
4. Continue based on verified repo state.

## Token Budget Rules

Memory should reduce token use, not increase it.

Never dump the entire PRD, TRD, historical sessions, full logs, full dependency lists, or full code snippets unless explicitly requested.

## Security Rules

Never write secrets to memory.

Before saving memory, scan for obvious key/token markers. If found, do not save and tell the user to rotate the credential if it may be real.
