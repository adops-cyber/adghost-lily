# 59 — Monitoring, Observability, Deployment, and Recovery

<tldr>Production software must be observable, recoverable, and deployable without guessing.</tldr>

## Purpose

Production software must be observable, recoverable, and deployable without guessing.

## Required Observability Plan

```md
## Logs
- Format: structured JSON preferred
- Correlation/request ID:
- Sensitive data redaction:
- Retention:

## Metrics
- Request rate:
- Error rate:
- Latency p50/p95/p99:
- Queue depth:
- DB query latency:
- CPU/memory/disk:
- Business metrics:

## Traces
- Frontend request → API → DB → worker/external service

## Alerts
| Signal | Threshold | Duration | Channel | Severity |
```

## Deployment Plan

```md
Environments:
- Local:
- Staging:
- Production:

Pipeline:
1. Lint/typecheck
2. Unit tests
3. Integration tests
4. Security gates
5. Build
6. Deploy to staging
7. Smoke tests
8. Production deploy
9. Post-deploy monitoring

Rollback:
- Trigger:
- Mechanism:
- Owner:
```

## Recovery Plan

- RTO: maximum acceptable recovery time.
- RPO: maximum acceptable data loss.
- Backup schedule.
- Restore test schedule.
- Incident runbook.

## Quality Gate: Launch → Maintenance

Do not launch unless:

- Logs, metrics, traces, and alerts exist for critical paths.
- Backups are active and restore has been tested.
- Rollback plan is documented.
- Security gates pass.
- Error budgets/SLOs are defined for serious products.

## Prompt

```md
Create a monitoring, deployment, and disaster recovery plan for this project.
Include logs, metrics, traces, alerts, dashboards, CI/CD pipeline, environments, rollback plan, backups, RTO/RPO, restore testing, incident response, and post-launch maintenance checks.
```
