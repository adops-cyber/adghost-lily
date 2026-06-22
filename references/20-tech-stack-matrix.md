# 20 — Tech Stack Matrix

<tldr>Pick the boring stack you can operate.</tldr>

## Frontend

| Stack | Best For | Watch Out |
|---|---|---|
| Astro | Static/content/SEO/tool sites | Backend required for secrets and dynamic workflows |
| Next.js | Apps, SSR, dashboards, hybrid sites | Server/client boundary confusion, deployment complexity |
| React + Vite | SPAs and dashboards | SEO requires extra planning |
| Vue/Nuxt | Apps and SSR sites | Same boundary/security issues as other SSR stacks |
| SvelteKit | Fast apps and SSR | Team familiarity |

## Backend

| Stack | Best For | Watch Out |
|---|---|---|
| Node/Nest/Express/Fastify | APIs, SaaS, dashboards, integrations | Validation and structure must be explicit |
| Python/FastAPI/Django | APIs, workers, data-heavy workflows | Dependency/runtime discipline |
| Go | High-performance APIs/services | Slower iteration for some teams |
| Laravel/PHP | CRUD/admin/business apps | Hosting and architecture discipline |
| Serverless | Simple APIs and spiky traffic | Cold starts, timeouts, vendor limits |

## Database

| Database | Best For | Watch Out |
|---|---|---|
| Postgres | Most serious apps | Indexes, migrations, backups |
| MySQL | Traditional web apps | JSON/query flexibility vs Postgres |
| MongoDB | Document-heavy flexible data | Relationships and consistency |
| SQLite | local/small/edge apps | Write concurrency and scaling |
| Redis | cache/queues/sessions | Not primary durable store unless designed for it |

## Auth

| Option | Best For | Watch Out |
|---|---|---|
| Clerk/Auth0 | Fast SaaS auth | Cost/vendor lock-in |
| Supabase Auth | Postgres/RLS apps | RLS must be correct |
| Firebase Auth | Firebase ecosystem | Data rules must be correct |
| Auth.js | Next.js apps | Session/security config |
| Custom JWT | Full control | Easy to get wrong |

## Hosting

| Hosting | Best For | Watch Out |
|---|---|---|
| Vercel | Next/static frontend | Backend/workers/cost limits |
| Cloudflare | static/edge/workers/CDN | Runtime limitations |
| VPS/Docker | custom backend/workers/cost control | You own security and ops |
| Railway/Render/Fly | easy app hosting | Cost and scaling constraints |

## Rule

Pick the boring stack you can operate. Technology choice is not a personality contest.
