# 17 — Debugging Playbooks

<tldr>1. State the exact error.</tldr>

## Universal Debugging Method

1. State the exact error.
2. State what changed recently.
3. Reproduce with the smallest case.
4. Identify boundary: frontend, API, backend, DB, auth, storage, external service, deploy.
5. Read logs closest to the failure.
6. Check config/env/secrets.
7. Check permissions/auth.
8. Check request/response shape.
9. Patch the smallest root cause.
10. Add regression test or monitoring.

## Frontend

- Build errors
- Hydration errors
- Route mismatch
- API CORS failure
- Auth state mismatch
- Environment variable exposure
- Bundle/performance issue

## Backend/API

- 400 validation
- 401 unauthenticated
- 403 unauthorized
- 404 route/resource
- 409 conflict
- 429 rate limited
- 500 server error
- Timeout
- External API failure

## Database

- Missing migration
- Constraint violation
- Missing index
- Wrong relationship
- Permission/RLS failure
- Slow query
- Connection pool exhaustion

## Prompt

```md
Debug this issue systematically.
Error/logs: [paste]
Stack: [stack]
What changed: [changes]
Expected behavior: [expected]
Actual behavior: [actual]

Find the likely root cause, affected layer, exact checks to run, safest fix, and regression test.
```
