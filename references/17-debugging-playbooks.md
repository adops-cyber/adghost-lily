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

## /lily bug sub-variants (browser-console · network · hydration) — moved from SKILL.md

Each uses the `/lily bug` Return contract (Status · Symptom · Root Cause · Affected layer/file · Smallest fix · Proof · Next).

#### `/lily bug browser-console`

Persona: Bug Investigator. For JS console errors, runtime exceptions, warnings in the browser.

- Evidence: exact console message + full stack, `file:line` (use sourcemaps), repro steps, browser/version, last deploy/commit.
- Likely causes (ranked): undefined/null access, bad import/missing default export, stale bundle/cache, build-time env var missing, blocked third-party script, CSP violation.
- Fix: map stack to source → reproduce → smallest guard/fix → confirm console is clean. Use the `/lily bug` Return contract.

#### `/lily bug network`

Persona: Bug Investigator. For failed/abnormal HTTP requests.

- Evidence: request URL + method, status code, response body, request/response headers, exact CORS error text, timing, Network HAR.
- Likely causes by class: `0`/CORS → CORS config or mixed content; `4xx` → wrong base URL/env, missing/expired auth, request-contract/validation; `5xx` → server error/timeout; throttling → rate limit.
- Fix: classify by status first, inspect both the client call and the server route, fix one layer, verify the request succeeds. Use the `/lily bug` Return contract.

#### `/lily bug hydration`

Persona: Bug Investigator. For SSR/CSR mismatches (React/Next/Nuxt/SvelteKit).

- Evidence: hydration warning text (e.g. "Hydration failed" / "Text content did not match"), the component, server-vs-client HTML diff, framework + version.
- Likely causes (ranked): non-deterministic render (`Date`/`Math.random`/locale), browser-only API during render, invalid HTML nesting, `typeof window` branching, mismatched state/props, third-party DOM mutation.
- Fix: isolate the component → make render deterministic or defer to client (`useEffect` / dynamic import `ssr:false`) → confirm the warning is gone. Use the `/lily bug` Return contract.
