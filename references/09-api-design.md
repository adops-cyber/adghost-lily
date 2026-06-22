# 09 — API Design Checklist

<tldr>Create APIs that are predictable, secure, rate-limited, testable, and easy to debug.</tldr>

## Goal

Create APIs that are predictable, secure, rate-limited, testable, and easy to debug.

## Required for Each Endpoint

- Method and path
- Purpose
- Public/private/admin
- Auth required?
- Roles allowed
- Request body/query params
- Validation rules
- Response shape
- Error codes
- Rate limit
- Audit log event
- Idempotency if needed
- Cache behavior if needed

## Security Checks

- Broken object-level authorization risk
- Broken authentication risk
- Mass assignment risk
- Excessive data exposure risk
- Unrestricted resource consumption risk
- Unsafe file input risk
- CORS mistake risk

## Prompt

```md
Create an API design for this project.
For each endpoint include method, path, purpose, auth, roles, request, validation, response, error codes, rate limits, audit logs, cache rules, and security risks.
```
