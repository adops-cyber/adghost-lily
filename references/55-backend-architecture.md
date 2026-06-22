# 55 — Backend Architecture Guide

<tldr>Define backend boundaries, modules/services, data ownership, background jobs, reliability patterns, and deployment shape.</tldr>

## Purpose

Define backend boundaries, modules/services, data ownership, background jobs, reliability patterns, and deployment shape.

## Architecture Pattern Selection

### Monolith
Use when:
- Small team
- MVP/early stage
- Simple domain
- Need speed over distributed complexity

### Modular Monolith
Default for most serious early products.
Use when:
- You need clean boundaries without microservice overhead.
- Domains are known but still evolving.
- You may extract services later.

### Microservices
Use only when:
- Multiple teams own different domains.
- Services need independent scaling/deployment.
- Isolation/compliance requirements justify operational cost.

### Serverless
Use when:
- Workload is spiky or event-driven.
- Functions are short-lived.
- Managed platform lock-in is acceptable.

### Event-Driven Architecture
Use when:
- Multiple consumers react to the same event.
- Slow or unreliable external systems are involved.
- Auditability and retryability matter.

## Backend Design Requirements

```md
## Backend Modules/Services
| Module | Responsibility | Owns Data? | Exposes API? | Publishes Events? |

## Business Logic Boundaries
- What belongs in backend:
- What must not live in frontend:

## Communication
- Sync HTTP:
- Async queue/event:
- Webhooks:

## Reliability
- Idempotency:
- Retry policy:
- Dead-letter queue:
- Circuit breaker:
- Timeouts:

## Security
- Input validation:
- Auth checks:
- Authorization checks:
- Secrets:
- Audit logs:
```

## Required Reliability Patterns

- Idempotency keys for payment/webhook/import/retryable writes.
- Timeouts on every external call.
- Retries only for safe/retryable operations.
- Dead-letter queues for failed background jobs.
- Circuit breakers for unstable downstream services.
- Structured logs with request/correlation IDs.

## Quality Gate: Backend → API/DB

Do not proceed unless:

- Module/service ownership is clear.
- Slow tasks are moved to workers.
- Sensitive logic is not planned for frontend.
- Idempotency is defined for retryable operations.
- Failure modes are named.

## Prompt

```md
Design the backend architecture for this project.
Include architecture pattern, modules/services, business logic boundaries, API layer, worker/queue design, external integrations, idempotency, retry policy, circuit breaker needs, logging, errors, security controls, deployment shape, and scale risks.
Tell me what is overengineered.
```
