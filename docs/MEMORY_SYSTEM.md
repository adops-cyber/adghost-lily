# Memory System Strategy

The memory system exists to reduce repeated context, not to store everything.

## Recommended Installation

```bash
node scripts/memory/init-memory.js
ln -sf ../../scripts/memory/auto-save-memory.sh .git/hooks/post-commit
```

## Agent Workflow

1. Read `.skill/stage-router.md`.
2. Read `.skill/memory/CLAUDE.md` if it exists.
3. Use session memory only when continuing active work.
4. Search deep memory only for old decisions, bugs, and conventions.
5. Save meaningful progress at the end of work.

## Maintenance

```bash
node scripts/memory/compress-memory.js
```

Use weekly or after heavy work sessions.
