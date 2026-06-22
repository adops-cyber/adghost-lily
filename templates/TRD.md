# 03 — TRD Checklist

## Goal

Define how the product will be technically built.

## Required Sections

- Architecture style: monolith, modular monolith, microservices, serverless, static site, hybrid
- Frontend stack
- Backend stack
- Database
- Auth
- Storage
- APIs
- Background jobs
- Caching
- Search
- Email/notifications
- Third-party integrations
- Deployment
- Observability
- Security controls
- Scaling path
- Cost risks
- Visual model — an Excalidraw architecture / data-flow diagram drawn before implementation (see `skills/excalidraw/SKILL.md`); link `docs/diagrams/<name>.excalidraw` and describe the flow in 3-5 lines

## Engineering Reality

Most early projects do not need microservices. Start with a modular monolith unless there is a real scaling, team, or isolation reason.

## Prompt

```md
Create a TRD for this project.
Project context: [details]
Preferred stack: [stack]
Expected usage: [traffic/users]

Recommend architecture, frontend, backend, database, auth, storage, APIs, workers, caching, integrations, deployment, monitoring, security, scaling path, and cost risks.
Tell me what is overengineering.
```
