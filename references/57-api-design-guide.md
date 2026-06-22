# 57 — API Design Guide

<tldr>Design APIs that are predictable, secure, debuggable, rate-limited, documented, and aligned with frontend/backend flows.</tldr>

## Purpose

Design APIs that are predictable, secure, debuggable, rate-limited, documented, and aligned with frontend/backend flows.

## RESTful Defaults

Use resource nouns:

```txt
GET    /api/v1/invoices
POST   /api/v1/invoices
GET    /api/v1/invoices/{invoiceId}
PATCH  /api/v1/invoices/{invoiceId}
DELETE /api/v1/invoices/{invoiceId}
```

Use action endpoints sparingly when the action is not simple CRUD:

```txt
POST /api/v1/invoices/{invoiceId}/send
POST /api/v1/payments/{paymentId}/refund
```

## Required Endpoint Specification

```md
## [METHOD] [PATH]

Purpose:
Public/private/admin:
Auth required:
Roles allowed:
Ownership rule:
Request params:
Request body:
Validation:
Success response:
Error responses:
Rate limit:
Idempotency:
Cache behavior:
Audit log:
Security risks:
```

## Response Format

```json
{
  "success": true,
  "data": {},
  "meta": {
    "request_id": "req_...",
    "timestamp": "2026-01-01T00:00:00Z"
  }
}
```

## Error Format

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The request failed validation",
    "details": []
  },
  "meta": {
    "request_id": "req_...",
    "timestamp": "2026-01-01T00:00:00Z"
  }
}
```

## API Design Requirements

- Version APIs intentionally.
- Use cursor pagination for large datasets.
- Validate content type.
- Limit request size.
- Return stable error codes.
- Never expose stack traces in production.
- Never return internal IDs if public IDs are required.
- Apply rate limits per endpoint and identity.
- Include idempotency for retryable writes.
- Document with OpenAPI where useful.

## Security Checks

For every endpoint check:

- Broken object-level authorization risk.
- Broken function-level authorization risk.
- Mass assignment risk.
- Excessive data exposure risk.
- Unrestricted resource consumption risk.
- Unsafe file/URL input risk.
- CORS and browser exposure risk.

## Quality Gate: API → Implementation

Do not proceed unless:

- Every endpoint has auth/role/ownership rules.
- Every endpoint has validation and error responses.
- Rate limits exist for public and sensitive endpoints.
- Pagination is defined for lists.
- OpenAPI/spec exists for non-trivial projects.

## Prompt

```md
Create a complete API design for this project.
Project context: [paste]
Flows: [paste]
DB schema summary: [paste]
Roles: [paste]

For each endpoint include method, path, purpose, auth, roles, ownership, request, validation, response, errors, rate limit, idempotency, cache behavior, audit log, and security risks. Also provide an OpenAPI skeleton for the critical endpoints.
```
