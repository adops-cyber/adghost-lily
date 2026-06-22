# 26 — Clean Build Protocol From Scratch to Production

<tldr>Use this when building a new app, website, SaaS, dashboard, API, admin panel, or tool site with an AI agent.</tldr>

Use this when building a new app, website, SaaS, dashboard, API, admin panel, or tool site with an AI agent.

## Zero-to-Production Order

1. Idea reality check
2. PRD
3. TRD
4. User/app/site/system flows
5. Feature scope and MVP cut
6. UI/UX/page/screen plan
7. Data model and database schema
8. API contract
9. Auth/RBAC/security model
10. Storage/upload plan
11. Frontend implementation plan
12. Backend implementation plan
13. Testing plan
14. Observability and logs
15. SEO/AEO/GEO/conversion if website
16. Launch checklist
17. Maintenance plan
18. Scalability/performance plan
19. Final audit

## Build Gates

| Gate | Cannot proceed until |
|---|---|
| PRD gate | user/problem/features/non-goals/success metrics are clear |
| TRD gate | stack, deployment, integrations, security constraints are clear |
| Flow gate | happy/failure/abuse/recovery paths are clear |
| DB gate | entities, ownership, indexes, migrations, backup impact are clear |
| API gate | endpoints, auth, validation, errors, rate limits are clear |
| Security gate | authz, secrets, uploads, abuse, logs are checked |
| Launch gate | tests, analytics, monitoring, backups, rollback are ready |

## What To Reject

Reject or challenge: “build full app now” without PRD/TRD, microservices without need, public APIs without abuse plan, uploads without hostile-file controls, AI without cost/privacy boundaries, scaling before traffic, and trendy stack choices without operational reason.

## Prompt

“Guide me through this project one stage at a time. Start with reality check and PRD gate. Do not move to code until PRD, TRD, flows, DB, API, auth/security, and implementation order are clear.”

## Repo Blueprint Gate

Before generating many files, produce a repo blueprint using `references/30-repo-structure-blueprints.md`.

The repo blueprint must define:

- repo model
- directory tree
- module boundaries
- env/secrets model
- package scripts
- docs files
- testing layout
- CI/deployment layout
- first implementation order

Do not create random folders while coding. If the structure needs to change, explain the migration plan first.
