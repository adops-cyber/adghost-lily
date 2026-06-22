# 28 — Agent Debugging Protocol

<tldr>Use this when an app fails to build, tests fail, APIs return errors, frontend breaks, deployment fails, or logs are confusing.</tldr>

Use this when an app fails to build, tests fail, APIs return errors, frontend breaks, deployment fails, or logs are confusing.

## Debugging Order

1. State the exact failing symptom.
2. Identify environment: local/dev/staging/prod.
3. Capture command, error, stack trace, status code, logs.
4. Find the first real error, not the last cascade error.
5. Map error to layer: frontend, backend, DB, auth, network, deploy, dependency, config.
6. Inspect related files.
7. Propose smallest fix.
8. Apply fix.
9. Verify.
10. Add regression guard if useful.

## Layer Triage

| Symptom | First checks |
|---|---|
| frontend white screen | console error, route, env var, hydration, API response |
| build failure | package manager, lockfile, TS error, import path, framework version |
| API 401/403 | auth token, session, RBAC, object ownership, middleware order |
| API 500 | server logs, validation, DB query, env var, external API |
| DB error | migration state, connection, constraints, indexes, transaction |
| slow page/API | network waterfall, query plan, N+1, cache headers, bundle size |
| deploy fail | build command, env vars, Node/Python version, adapter, logs |
| cron/worker fail | queue state, retry policy, idempotency, timeouts, logs |

## Debug Output Template

```md
## Symptom
## Likely Layer
## Evidence
## Root Cause
## Smallest Fix
## Verification
## Regression Guard
```

## Prompt

“Debug this systematically. Identify the first real error, likely layer, evidence, smallest fix, exact files to inspect, commands to run, and how to verify. Do not guess APIs or config keys.”
