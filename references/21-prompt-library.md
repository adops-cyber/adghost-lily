# 21 — Prompt Library

<tldr>md</tldr>

## Start a Project

```md
Use Lily.
I want to build [project].
Type: [app/site/SaaS/dashboard/API/tool/blog]
Goal: [goal]
Target users: [users]
Current stage: [idea/planning/building/live]
Stack preference: [stack]
Be strict. Start with reality check, missing decisions, V1 scope, and next artifact.
```

## PRD

```md
Create a complete PRD for [project].
Include overview, target users, problems, goals, non-goals, roles, features, user stories, acceptance criteria, success metrics, V1 scope, future scope, and risks.
Be strict and remove unnecessary scope.
```

## TRD

```md
Create a TRD for [project].
Recommend architecture, frontend, backend, database, auth, storage, APIs, workers, caching, integrations, deployment, monitoring, security, scaling path, and cost risks.
```

## Flow

```md
Create user flow, admin flow, and backend/system flow for [project].
Show every step, decision, database change, API call, error state, notification, and audit log.
```

## API

```md
Create API design for [project].
For each endpoint include method, path, purpose, auth, roles, request, validation, response, errors, rate limits, audit logs, cache rules, and security risks.
```

## DB

```md
Design the database schema for [project].
Include tables, columns, relationships, indexes, constraints, status enums, audit logs, RLS/access rules, migrations, and backups.
```

## Security

```md
Perform a defensive security review for [project].
Check auth, authorization, APIs, DB, file uploads, secrets, CORS, CSRF, XSS, injection, rate limits, logs, webhooks, public endpoints, admin actions, and external integrations.
Give mitigations and tests.
```

## Website SEO

```md
Create website SEO/AEO/GEO and conversion plan for [project].
Include page map, keywords, intent, technical SEO, on-page SEO, schema, internal links, blog strategy, answer blocks, credibility signals, tracking, and 30-day roadmap.
```

## Debugging

```md
Debug this issue systematically.
Logs/error: [paste]
Stack: [stack]
What changed: [changes]
Expected: [expected]
Actual: [actual]
Find root cause, checks, fix, and regression test.
```

## Final Audit

```md
Perform a final launch audit for [project].
Give verdict, critical issues, high/medium/low fixes, what to remove, what to rebuild, what to keep, 7-day plan, and 30-day plan.
```

## Repo Structure Prompt

```txt
Before coding, create a repo blueprint for this project. Choose the right repo model, generate the directory tree, explain boundaries, env files, package scripts, docs, testing layout, security boundaries, and first implementation order. Keep it framework-appropriate and maintainable.
```
