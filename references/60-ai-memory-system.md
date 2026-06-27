# AI Memory System

<tldr>This reference defines how an AI coding agent should preserve project context without bloating the context window.</tldr>

## Purpose

This reference defines how an AI coding agent should preserve project context without bloating the context window.

The goal is not to remember everything. The goal is to keep a compact, reliable working map of:

- current project stage
- active tasks
- architecture decisions
- repo conventions
- recurring bugs and fixes
- dependency decisions
- deployment constraints
- user-approved preferences

## Core Rule

Memory is advisory context, not authority.

If memory conflicts with the current repository, tests, configuration, or user instruction, the agent must treat memory as stale and verify from source.

## Three-Tier Memory Model

### Tier 1: Hot Memory

Location:

```txt
.skill/memory/CLAUDE.md
```

Always-loaded, short, high-signal memory. Keep it under roughly 150 lines.

Store only project name, current stage, active task, current tech stack, key repo commands, critical architecture decisions, dangerous constraints, and latest handoff summary.

Do not store long logs, full code, full PRDs, full debugging history, or old task details.

### Tier 2: Session Memory

Location:

```txt
.skill/memory/sessions/current.json
```

Stores current working-session data: files touched, commands run, errors encountered, fixes attempted, decisions made, next tasks, and commits made.

### Tier 3: Deep Memory

Location:

```txt
.skill/memory/knowledge/
```

Stores long-term facts and structured project knowledge: `project.json`, `architecture.json`, `patterns.json`, `bugs.json`, `dependencies.json`, and optional `facts.jsonl`.

Deep memory is loaded only when relevant.

## Load Policy

Agents must not load all memory automatically.

1. Always read hot memory if available.
2. Read session memory only when continuing recent work.
3. Search deep memory only when the user asks about old decisions, old bugs, architecture history, or project conventions.
4. Never paste large memory files into context unless the user requests a full export.

## Write Policy

Write memory only when the information is durable.

Good memory:

- Project uses Postgres with Drizzle.
- Stripe webhook must use raw body parser.
- Decision ADR-004: use modular monolith, not microservices.
- Bug: auth refresh loop fixed by excluding `/auth/refresh` from interceptor.

Bad memory:

- Ran npm install.
- Fixed typo.
- User said okay.
- Temporary console log added.

## Promotion Rules

Promote a fact to hot memory only if it is likely useful in many future sessions, confidence is high, it affects build/debug/security behavior, and it remains true across multiple tasks.

## Pruning Rules

Memory must be pruned when a decision is superseded, a bug is obsolete, a dependency is removed, a stage is completed, or hot memory grows too large.

## Safety

Do not store secrets in memory.

Never store API keys, passwords, private keys, tokens, session cookies, full `.env` contents, or personal data that is not needed for engineering.

If a secret is detected in memory, remove it and recommend credential rotation.
