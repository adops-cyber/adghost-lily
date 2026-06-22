# 03 — TRD Checklist

<tldr>Define how the product will be technically built.</tldr>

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
