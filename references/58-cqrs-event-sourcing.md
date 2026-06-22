# 58 — CQRS, Events, Sagas, and Advanced Backend Patterns

<tldr>Use advanced patterns only when they solve a real problem.</tldr>

## Purpose

Use advanced patterns only when they solve a real problem. Do not add CQRS/event sourcing/microservices because they sound professional.

## Event-Driven Patterns

### Event Notification
Producer emits a lightweight event; consumer fetches details.
Good for loose coupling.

### Event-Carried State Transfer
Event contains enough data for the consumer.
Good when consumers should not call producer again.

### Outbox Pattern
Write DB state and pending event in the same transaction; worker publishes later.
Use for reliable event publication.

### Saga
Coordinates multi-step business operations across services.
Use when distributed transactions are not available.

### CQRS
Separate write model from read model.
Use when read/write patterns are very different.

### Event Sourcing
Events are the source of truth.
Use only when auditability and historical reconstruction justify complexity.

## Use/Do-Not-Use Matrix

| Pattern | Use When | Avoid When |
|---|---|---|
| Queue/Worker | Slow/retryable task | Immediate response required |
| Outbox | Must not lose events | Simple single-service app with no events |
| CQRS | Read model differs heavily | CRUD app/MVP |
| Event sourcing | Full history is core requirement | Team lacks expertise |
| Saga | Multi-service workflow | Modular monolith can handle transaction |

## Prompt

```md
Review whether this project needs async events, queues, CQRS, sagas, or event sourcing.
Project context: [paste]
Workflows: [paste]
Scale/consistency requirements: [paste]

Recommend only the patterns that solve real problems. Explain tradeoffs, failure modes, and simpler alternatives.
```
