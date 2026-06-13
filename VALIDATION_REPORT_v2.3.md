# AdGhost Lily v2.3 Validation Report

Release: `2.3.0-execution-router`

## Added

- Execution contracts
- Command permission policy
- Existing repo map system
- PRP feature execution
- Lily personas
- Worktree/sandbox guidance
- AI quality checks / CI gates
- Golden test definitions
- Example runs
- Public simplified docs
- `/lily` and `/al` command layer

## Validation targets

- shell syntax
- Python compile
- Node syntax
- JSON validity
- agent-pack validator
- memory-system validator
- command contract validator
- golden test definition validator
- setup-project smoke test
- repo-map smoke test
- secret scan
- token-budget check

## Token strategy

Agent routers remain compact. Detailed content lives in references and is loaded on demand.

Correct use:

```txt
command router + execution contract + 1-3 domain docs + memory only if useful
```
