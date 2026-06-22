# AI Quality Checks and CI Gates

<tldr>Purpose: turn Lily guidance into repeatable checks.</tldr>

Purpose: turn Lily guidance into repeatable checks.

## Gate levels

| Level | Meaning |
|---|---|
| info | advisory finding |
| warning | should fix soon |
| error | must fix before merge |
| no-deploy | must fix before production |

## Check categories

- repo structure;
- docs drift;
- PRD/TRD/PRP presence for non-trivial work;
- security baseline;
- dependency/package verification;
- frontend quality;
- UI/accessibility quality;
- backend/API quality;
- database/migration safety;
- test coverage and smoke tests;
- memory size/staleness.

## CI behavior

CI should be useful, not noisy:
- fail on secrets and critical security issues;
- warn on missing docs for early projects;
- fail on invalid JSON/syntax;
- fail on oversized always-loaded agent rules;
- warn on stale memory or missing repo map.

## AI check format

Each check file should include:

```md
# Check Name
## Scope
## Severity
## What to inspect
## Bad patterns
## Good patterns
## Pass criteria
## Suggested fix
```

## Source-controlled AI checks

Use `checks/*.md` as readable quality gates for AI agents and humans. The workflow can validate structure while humans/agents use the check files during reviews.
