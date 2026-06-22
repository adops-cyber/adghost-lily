# Stack-Specific Repo Patterns

<tldr>Use this when the user names a stack or asks where files should go.</tldr>

Use this when the user names a stack or asks where files should go. Do not force one stack’s structure onto another. Match conventions, then add security and maintainability boundaries.

## Frontend Stacks

### React + Vite

```txt
src/
├── main.tsx
├── app/
├── routes/
├── features/
├── components/
├── hooks/
├── lib/
│   ├── api/
│   ├── auth/
│   └── env.ts
├── styles/
└── tests/
```

Rules: keep feature modules grouped, keep API clients in `lib/api`, validate env at startup, avoid global state for everything.

### Next.js App Router

```txt
app/
├── (marketing)/
├── (dashboard)/
├── api/
├── layout.tsx
└── page.tsx
components/
features/
lib/
server/
```

Rules: server-only secrets stay in server files; route handlers require validation/rate limits; use middleware carefully; avoid mixing SEO pages and authenticated app structure without route groups.

### Astro Content / Tool Site

```txt
src/
├── pages/
├── layouts/
├── components/
├── content/
├── lib/
└── styles/
public/
```

Rules: optimize for static output, content collections, image performance, schema, sitemap, and internal linking. Dynamic tool endpoints need server/proxy protection.

## Backend Stacks

### Express / Fastify

```txt
src/
├── config/
├── routes/
├── modules/
├── services/
├── repositories/
├── middleware/
├── validators/
├── errors/
├── logger/
└── server.ts
```

Rules: no business logic in routes; use schema validators; central error handler; request IDs; structured logs; auth and rate limiting middleware.

### NestJS

```txt
src/
├── app.module.ts
├── main.ts
├── common/
├── config/
└── modules/
    └── feature/
        ├── feature.controller.ts
        ├── feature.service.ts
        ├── feature.module.ts
        ├── dto/
        ├── entities/ or schemas/
        └── guards/
```

Rules: guards for auth/roles, interceptors for logging/serialization, DTO validation, services for business logic, modules by domain.

### FastAPI

```txt
app/
├── main.py
├── core/
├── api/
│   └── v1/
├── models/
├── schemas/
├── services/
├── repositories/
├── workers/
└── tests/
```

Rules: Pydantic schemas for contracts, dependency injection for auth/session, service/repository split, Alembic migrations, background jobs separated.

### Django

```txt
project/
├── settings/
├── urls.py
apps/
├── accounts/
├── billing/
├── content/
└── core/
templates/
static/
tests/
```

Rules: app per domain, split settings, never put secrets in settings files, use migrations, permissions, admin hardening.

### Laravel

```txt
app/
├── Http/Controllers/
├── Http/Middleware/
├── Models/
├── Services/
├── Policies/
├── Jobs/
routes/
database/migrations/
tests/
```

Rules: policies for authorization, form requests for validation, queues for async work, config via env, migrations required.

## Database / ORM Patterns

### Prisma

```txt
prisma/
├── schema.prisma
├── migrations/
└── seed.ts
src/db/
```

Rules: migrations committed; avoid destructive migration without backup; keep query-heavy logic visible and indexed.

### Drizzle

```txt
db/
├── schema/
├── migrations/
└── seed/
src/db/
```

Rules: schema split by domain for large projects; migration generation checked into Git.

### Raw SQL / Postgres

```txt
db/
├── migrations/
├── functions/
├── policies/
├── seeds/
└── rollback/
```

Rules: one migration per change; include indexes/constraints; RLS policies tested; rollback notes for risky changes.

## Infra / Deployment Patterns

### Dockerized App

```txt
infra/
├── docker/
├── compose.yaml
├── nginx/
└── README.md
```

Rules: no secrets in compose committed; healthchecks required; logs routed; volumes/backups documented.

### Cloudflare Workers / Pages

```txt
src/
├── worker.ts
├── routes/
├── lib/
└── env.ts
wrangler.toml
```

Rules: bindings typed, secrets set through platform, edge runtime limitations respected, caching/rate-limits planned.

### Vercel / Netlify

Rules: serverless limits matter; background jobs do not belong in request handlers; long-running tasks need queues/workers.

## Debugging Benefit

A good structure makes bugs easy to localize:

| Symptom | First folder to inspect |
|---|---|
| Button/UI broken | frontend feature/component folder |
| API 401/403 | auth middleware, guards, policies, session code |
| API 400 | validators/schemas/DTOs |
| API 500 | service layer, logs, central error handler |
| Wrong data | repository/query/schema/migration |
| Slow page | route loader, API call, DB query, cache |
| Job failed | worker/job/retry/dead-letter logs |
| SEO issue | pages/content/layout/metadata/sitemap |
| File upload issue | upload validator, storage client, signed URL code |

## Next Prompt

“Given my tech stack [stack], generate the exact repo structure using the correct framework conventions and explain where each major feature, API, DB migration, test, and security control should live.”
