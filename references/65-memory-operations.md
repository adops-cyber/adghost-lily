# Memory Operations

<tldr>Memory exists to reduce repeated explanation and token waste.</tldr>

## Purpose

Memory exists to reduce repeated explanation and token waste. It must not become a second messy codebase.

## Commands

```bash
scripts/memory/init-memory.js
scripts/memory/search-memory.sh "query"
scripts/memory/snapshot-memory.sh "description"
scripts/memory/compress-memory.js
scripts/memory/auto-save-memory.sh
```

## When to Search Memory

Search memory when:

- a bug looks similar to a previous bug
- the user asks what was decided earlier
- you need project conventions
- you need current stage/progress
- architecture decisions are unclear

Do not search memory for every small task.

## When to Save Memory

Save memory for:

- architecture decisions
- solved bugs and root causes
- project conventions
- stage completions
- important commands
- deployment constraints
- recurring risks

Do not save secrets, full logs, full code, temporary failed attempts, or random conversation filler.

## Snapshot Rules

Take a snapshot before:

- large refactors
- schema migrations
- auth/security changes
- deployment changes
- major package upgrades

## Staleness Rule

If memory conflicts with current repository files, tests, or user instruction, treat memory as stale.
