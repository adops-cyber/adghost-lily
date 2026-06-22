# Repo Structure Blueprints

<tldr>Use this before writing code or scaffolding files.</tldr>

Use this before writing code or scaffolding files. A clean repo is not decoration; it is how future debugging, security review, onboarding, scaling, and agent work stay sane.

## Goal

Produce a repo layout that makes these boundaries obvious:

- product docs vs implementation code
- frontend vs backend vs shared packages
- public config vs secrets
- API contracts vs implementation
- database schema/migrations vs seed/demo data
- tests vs source
- scripts vs app runtime code
- infrastructure/deployment vs business logic
- generated files vs human-owned files

## Non-Negotiable Rule

Before creating a new project, the agent must output a **Repo Blueprint** and get implicit or explicit acceptance before large code generation. For tiny experiments, still create a minimal tree and explain what is intentionally omitted.

## Repo Blueprint Output Contract

```md
## Repo Type
[frontend-only | backend-api | fullstack-monorepo | SaaS/dashboard | SEO/content site | worker/data pipeline | package/tool | mobile | other]

## Why This Structure
- [reason 1]
- [reason 2]

## Directory Tree
```txt
...
```

## Boundary Rules
- What belongs in frontend
- What belongs in backend
- What belongs in shared packages
- What must never be committed

## Environment Files
- `.env.example` keys only, no secrets
- `.env.local` ignored
- production secrets stored in platform secret manager

## Package Scripts
- dev
- build
- test
- lint
- typecheck
- db:migrate if relevant
- db:seed if relevant

## Testing Layout
- unit
- integration
- e2e
- security/abuse tests if relevant

## Docs To Create
- `docs/PRD.md`
- `docs/TRD.md`
- `docs/API.md`
- `docs/SECURITY.md`
- `docs/OPERATIONS.md`
- `docs/CHANGELOG.md`

## First Implementation Order
1. repo skeleton
2. env validation
3. basic app boot
4. auth/session if needed
5. DB migrations if needed
6. API contracts
7. UI shell
8. tests/verification
```

## Choose the Right Repo Model

| Project | Recommended model | Avoid |
|---|---|---|
| Simple marketing site | single app repo | monorepo, microservices |
| SEO/blog/tool site | content-first repo | heavy client app for static pages |
| SaaS dashboard | fullstack app or monorepo | scattered frontend/backend repos without contracts |
| API service | backend repo | mixing UI code into service folders |
| Large product with web + API + workers | monorepo | premature microservices |
| Worker/cron/data pipeline | service repo or monorepo package | hiding jobs inside frontend app |
| Package/MCP/agent tool | package repo | app-style structure with irrelevant pages |

## Blueprint: Fullstack Monorepo

Use when the project has a web app, backend API, shared types, DB schema, workers, and deployment scripts.

```txt
project-name/
├── README.md
├── AGENTS.md
├── package.json
├── pnpm-workspace.yaml
├── turbo.json                         # optional for JS monorepos
├── .gitignore
├── .env.example
├── docs/
│   ├── PRD.md
│   ├── TRD.md
│   ├── FLOWS.md
│   ├── API.md
│   ├── DATABASE.md
│   ├── SECURITY.md
│   ├── OPERATIONS.md
│   └── DECISIONS/
├── apps/
│   ├── web/
│   │   ├── src/
│   │   ├── public/
│   │   ├── tests/
│   │   └── package.json
│   ├── api/
│   │   ├── src/
│   │   ├── tests/
│   │   └── package.json
│   └── worker/
│       ├── src/
│       ├── tests/
│       └── package.json
├── packages/
│   ├── shared/
│   │   ├── src/types/
│   │   ├── src/validation/
│   │   └── package.json
│   ├── ui/
│   ├── config/
│   └── logger/
├── db/
│   ├── migrations/
│   ├── seeds/
│   └── schema/
├── infra/
│   ├── docker/
│   ├── nginx/
│   ├── terraform/                    # optional
│   └── compose.yaml
├── scripts/
├── tests/
│   ├── e2e/
│   └── smoke/
└── .github/
    └── workflows/
```

Boundary rules:

- `apps/web` never imports server secrets.
- `apps/api` owns auth, authorization, validation, and business logic.
- `apps/worker` owns background jobs, cron tasks, queues, scraping, report fetching, emails, and async work.
- `packages/shared` contains types/validation that are safe for client use.
- `db/` contains migrations and schema history. No manual production DB edits without migration record.
- `infra/` contains deployment/runtime config, not app logic.

## Blueprint: Frontend-Only App

Use for static apps, landing pages, demos, or apps that consume an external backend.

```txt
project-name/
├── README.md
├── AGENTS.md
├── package.json
├── .env.example
├── docs/
│   ├── PRD.md
│   ├── UI_UX.md
│   └── SEO.md
├── src/
│   ├── app/ or pages/
│   ├── components/
│   ├── features/
│   ├── hooks/
│   ├── lib/
│   ├── styles/
│   └── tests/
├── public/
├── scripts/
└── .github/workflows/
```

Rules:

- No private API keys.
- External calls that need secrets must go through a backend/proxy.
- Keep API clients isolated in `src/lib/api`.
- Keep feature code grouped by business area, not random component dumping.

## Blueprint: Backend API Service

Use for Express/Fastify/NestJS/FastAPI/Django/Laravel/Rails/Go APIs.

```txt
project-name/
├── README.md
├── AGENTS.md
├── .env.example
├── docs/
│   ├── API.md
│   ├── DATABASE.md
│   ├── SECURITY.md
│   └── OPERATIONS.md
├── src/ or app/
│   ├── config/
│   ├── modules/ or domains/
│   ├── routes/ or controllers/
│   ├── services/
│   ├── repositories/
│   ├── middleware/
│   ├── jobs/
│   ├── validators/
│   ├── errors/
│   ├── logger/
│   └── main.*
├── db/
│   ├── migrations/
│   └── seeds/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── security/
├── scripts/
└── infra/
```

Rules:

- Controllers/routes parse requests and return responses only.
- Services own business logic.
- Repositories/data-access own persistence.
- Validators/schemas own input contracts.
- Middleware owns auth, rate limits, request IDs, CORS, CSRF, and logging.
- Tests include permission/tenant/object-level access checks.

## Blueprint: SaaS / Dashboard

Use for admin panels, partner dashboards, client portals, analytics systems, and B2B SaaS.

```txt
project-name/
├── docs/
│   ├── PRD.md
│   ├── ROLES_PERMISSIONS.md
│   ├── TENANCY_MODEL.md
│   ├── DATA_MODEL.md
│   └── AUDIT_LOGS.md
├── apps/web/src/
│   ├── app/
│   ├── features/
│   │   ├── auth/
│   │   ├── dashboard/
│   │   ├── users/
│   │   ├── billing/
│   │   └── settings/
│   ├── components/
│   └── lib/
├── apps/api/src/
│   ├── modules/
│   │   ├── auth/
│   │   ├── tenants/
│   │   ├── users/
│   │   ├── audit-logs/
│   │   └── notifications/
│   └── middleware/
└── db/migrations/
```

Rules:

- Define roles before screens.
- Define object ownership before APIs.
- Add audit logs for admin actions, permission changes, billing, deletes, exports, and security events.
- Never trust UI-hidden controls as security.

## Blueprint: SEO / Blog / Tool Website

Use for Astro, Next.js, Nuxt, Eleventy, Hugo, or static content-heavy websites.

```txt
project-name/
├── README.md
├── AGENTS.md
├── .env.example
├── docs/
│   ├── SEO_STRATEGY.md
│   ├── CONTENT_MODEL.md
│   ├── INTERNAL_LINKING.md
│   └── CONVERSION.md
├── src/
│   ├── pages/
│   ├── layouts/
│   ├── components/
│   ├── content/
│   │   ├── blog/
│   │   ├── tools/
│   │   └── pages/
│   ├── lib/
│   └── styles/
├── public/
│   ├── images/
│   ├── icons/
│   └── robots.txt
├── scripts/
│   ├── generate-sitemap.*
│   └── check-links.*
└── tests/
    ├── seo/
    └── smoke/
```

Rules:

- Content structure is a product decision, not random files.
- Every important page needs title, meta description, canonical, H1, schema where useful, internal links, and conversion path.
- Tool APIs can be public but must have rate limits, validation, caching, and abuse controls.

## Blueprint: Worker / Queue / Data Pipeline

Use for crawlers, monitoring workers, report fetchers, email jobs, sync systems, queues, and cron services.

```txt
project-name/
├── docs/
│   ├── PIPELINE.md
│   ├── JOBS.md
│   ├── RETRIES.md
│   └── OPERATIONS.md
├── src/
│   ├── jobs/
│   ├── queues/
│   ├── workers/
│   ├── schedulers/
│   ├── clients/
│   ├── repositories/
│   ├── validators/
│   ├── logger/
│   └── main.*
├── db/migrations/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
├── scripts/
└── infra/
```

Rules:

- Jobs must be idempotent.
- Retries must have limits and dead-letter handling.
- Store job logs and failure reasons.
- Separate scheduler trigger from worker execution.
- Add cost and rate-limit protection for external APIs.

## Blueprint: Package / Skill / MCP / Agent Tool

Use for reusable libraries, CLI tools, MCP servers, prompt packs, and LLM skill repositories.

```txt
project-name/
├── README.md
├── AGENTS.md
├── LICENSE
├── CHANGELOG.md
├── SECURITY.md
├── docs/
├── src/
├── tests/
├── examples/
├── templates/
├── references/
├── scripts/
└── package.json / pyproject.toml / go.mod
```

Rules:

- Examples must not contain real secrets.
- Public API must be documented.
- Versioning and changelog required.
- Include validation scripts.
- Include minimal install/use docs.

## Bad Repo Structures To Reject

Reject or challenge these:

- `components/` containing business logic, API calls, auth checks, and random helpers.
- one giant `utils/` folder with unrelated code.
- backend code inside frontend route handlers without clear boundary.
- migrations mixed with random SQL snippets.
- `.env` committed.
- hardcoded URLs and tokens in source.
- no `docs/` for non-trivial apps.
- no tests folder.
- no error/logging structure.
- no ownership/permission document for multi-user apps.
- no operations document for cron/worker/API systems.

## Next Prompt

“Create the repo blueprint for this project before coding. Choose the correct repo model, generate the directory tree, explain boundaries, env files, package scripts, testing layout, docs, and first implementation order.”
