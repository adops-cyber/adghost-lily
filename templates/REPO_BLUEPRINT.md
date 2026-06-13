# Repo Blueprint

## Project

Name: `[project name]`  
Type: `[frontend-only | backend-api | fullstack-monorepo | SaaS/dashboard | SEO/content site | worker/data pipeline | package/tool | mobile | other]`  
Stack: `[stack]`

## Structure Decision

Chosen repo model: `[model]`

Why:

- `[reason]`
- `[reason]`

Rejected alternatives:

- `[alternative]` — `[why rejected]`

## Directory Tree

```txt
[repo]/
├── README.md
├── AGENTS.md
├── .env.example
└── ...
```

## Boundary Rules

| Area | Owns | Must not contain |
|---|---|---|
| frontend | UI, UX state, public client code | secrets, server-only logic |
| backend | auth, authorization, validation, business logic | UI state |
| database | migrations, constraints, indexes | random manual SQL without migration |
| workers | async jobs, cron, queues | user-request request/response UI logic |
| shared | safe types, validators, constants | private keys, server-only clients |
| infra | deployment/runtime config | business logic |
| docs | decisions and operating guide | secrets |

## Environment Model

- `.env.example` committed with placeholder keys only.
- `.env`, `.env.local`, production secrets ignored.
- Required env validation exists in `[file]`.
- Secrets stored in `[platform secret manager]`.

## Scripts

```json
{
  "dev": "...",
  "build": "...",
  "test": "...",
  "lint": "...",
  "typecheck": "...",
  "format": "..."
}
```

## Documentation Files

- [ ] `docs/PRD.md`
- [ ] `docs/TRD.md`
- [ ] `docs/FLOWS.md`
- [ ] `docs/API.md`
- [ ] `docs/DATABASE.md`
- [ ] `docs/SECURITY.md`
- [ ] `docs/OPERATIONS.md`
- [ ] `docs/DECISIONS/`

## Testing Layout

- Unit tests: `[path]`
- Integration tests: `[path]`
- E2E tests: `[path]`
- Security/abuse tests: `[path]`
- Smoke tests: `[path]`

## First Implementation Order

1. Create skeleton folders and root config.
2. Add `.env.example` and env validation.
3. Add docs placeholders.
4. Add app boot with healthcheck.
5. Add DB migrations if relevant.
6. Add API contracts if relevant.
7. Add auth/session skeleton if relevant.
8. Add UI shell if relevant.
9. Add tests and CI.
10. Start feature implementation.

## Verification

Commands:

```bash
[commands]
```

Expected result:

```txt
[expected result]
```
