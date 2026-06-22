# 08 — Backend Architecture Checklist

<tldr>Put sensitive logic, validation, authorization, integrations, and durable workflows in the backend.</tldr>

## Goal

Put sensitive logic, validation, authorization, integrations, and durable workflows in the backend.

## Checks

- Backend owns business rules.
- Input validation exists for every endpoint.
- Authentication is checked where required.
- Authorization/ownership is checked per resource.
- Public endpoints are rate-limited.
- Expensive tasks use workers/queues.
- External API calls go through backend proxy when secrets are involved.
- Errors do not leak secrets.
- Logs avoid sensitive data.
- Idempotency exists for retries/webhooks/payments.
- Background jobs have retry and dead-letter strategy.

## Architecture Choices

- Modular monolith for most early products.
- Microservices only when scale/team/isolation demands it.
- Serverless for spiky workloads, simple APIs, scheduled jobs.
- VPS/container stack when long-running workers, custom networking, or cost control matter.

## Prompt

```md
Design/review the backend architecture.
Include services/modules, business logic boundaries, API layer, validation, auth, authorization, background jobs, external integrations, logging, error handling, deployment, and scaling risks.
```
