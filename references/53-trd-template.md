# 53 — TRD Template and Architecture Decision Gate

<tldr>A TRD translates the PRD into technical decisions: architecture, stack, data model, APIs, auth, security, deployment, observability, and scaling path.</tldr>

## Purpose

A TRD translates the PRD into technical decisions: architecture, stack, data model, APIs, auth, security, deployment, observability, and scaling path.

## When to Load

Load this when the user asks for a TRD, technical plan, system architecture, stack recommendation, or implementation blueprint.

## Required Output Sections

```md
# TRD — [Project Name]

## 1. Technical Overview
- Architecture style: monolith | modular monolith | microservices | serverless | static/hybrid
- Scale target:
- Availability target:
- Latency targets:
- Data volume estimate:

## 2. Architecture Decision Records
For each major decision:
- Context:
- Decision:
- Alternatives considered:
- Consequences:
- Status: proposed | accepted | rejected

Required ADRs:
- Frontend framework
- Backend framework/runtime
- Database
- API style
- Authentication method
- Deployment platform
- Caching strategy
- Queue/worker strategy, if needed
- File storage
- Search, if needed

## 3. System Architecture
Describe using C4-style levels:
- Context: users and external systems
- Containers: frontend, API, DB, workers, cache, storage
- Components: modules/services inside backend

## 4. Tech Stack
- Frontend:
- Backend:
- Database:
- Cache:
- Queue/workers:
- Storage:
- Search:
- Observability:
- Deployment:

## 5. Data Model Summary
List major entities and relationships. Full schema belongs in the DB design stage.

## 6. API Design Summary
List API groups and critical endpoints. Full OpenAPI/API design belongs in the API stage.

## 7. Auth and Authorization
- Auth method:
- Session/token strategy:
- Roles:
- Permission model:
- MFA requirements:
- Sensitive routes:

## 8. Security Model
- Secrets:
- Input validation:
- Rate limiting:
- File upload policy:
- Dependency security:
- Logging/redaction:
- Security gates:

## 9. Performance and Scalability
- Expected bottlenecks:
- Caching plan:
- DB indexing plan:
- Worker/queue plan:
- CDN/static assets plan:
- Scale trigger metrics:

## 10. Monitoring and Observability
- Logs:
- Metrics:
- Traces:
- Alerts:
- Dashboards:
- SLOs:

## 11. Deployment and CI/CD
- Environments:
- Pipeline:
- Test gates:
- Security gates:
- Rollback:

## 12. Disaster Recovery
- Backup strategy:
- RTO:
- RPO:
- Restore testing:
```

## Architecture Defaults

- Start with **modular monolith** for most early products.
- Use microservices only when team ownership, scale isolation, or compliance requires it.
- Use serverless for spiky/simple/event-driven workloads.
- Use queues/workers for slow, retryable, or external operations.

## Quality Gate: TRD → Flows/Architecture

Do not proceed unless:

- Every major technical decision has an ADR.
- The architecture matches actual scale and team size.
- Security and observability are included, not postponed.
- The scaling path is realistic.
- Overengineering has been called out.

## Prompt

```md
Create a TRD for this project.
PRD summary: [paste]
Preferred stack: [stack]
Expected users/traffic/data: [estimate]
Constraints: [budget/hosting/team]

Include architecture style, ADRs, system architecture, tech stack, data model summary, API summary, auth model, security model, performance/scaling plan, observability, deployment, CI/CD, disaster recovery, and overengineering warnings.
```
