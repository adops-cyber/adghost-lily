# Stage Prompts for AI Builders

Use this file to drive Claude Code, Cursor, Codex, Antigravity, Cline, Roo, Windsurf, Continue, Copilot, Gemini, or any chat LLM through a clean build.

## Global Rules for Every Stage

- First read `.skill/stage-router.md` if it exists.
- Load only the current stage reference; do not dump all docs into context.
- Use memory only when relevant: `.skill/memory/CLAUDE.md`, current session, then targeted memory search.
- Every stage output must include: deliverables, risks, verification, next prompt.
- If implementation touches auth, database, payments, file upload, external requests, deployment, or secrets, include a security gate.
- When fixing bugs, reference the relevant docs/files used for the fix, not vague guesses.

---

## Stage 1 — Idea Validation

```txt
You are in Stage 1: Idea Validation.
Use references/01-idea-discovery.md and references/52-prd-template.md only if needed.
Validate the problem before solution design.
Output: reality check, target users, problem statement, value proposition, assumptions, risks, success metrics, and next validation steps.
Be skeptical. Challenge weak demand, vague users, fake monetization, and overbuilt scope.
```

## Stage 2 — PRD

```txt
You are in Stage 2: PRD Creation.
Use references/52-prd-template.md.
Create a PRD with problem statement, personas, SMART goals, success metrics, user stories, MoSCoW scope, EARS requirements, NFRs, constraints, assumptions, out-of-scope, dependencies, risks, and open questions.
Each requirement must be testable. Link requirements to later testing and debugging checks.
```

## Stage 3 — TRD

```txt
You are in Stage 3: TRD Creation.
Use references/53-trd-template.md, references/55-backend-architecture.md, references/56-database-schema-guide.md, references/57-api-design-guide.md, and references/67-doc-reference-map.md only as needed.
Create architecture decisions, tech stack choice, system boundaries, data model overview, API strategy, auth/security model, observability, deployment, scalability, and disaster recovery.
For each decision, give alternatives rejected and consequences.
```

## Stage 4 — User/App/System Flows

```txt
You are in Stage 4: Flow Design.
Use references/54-user-flow-guide.md.
Create user flows, screen flows, API sequence flows, error flows, state machines, notification flows, and data flow.
Every critical user journey must have loading, empty, error, success, retry, and abuse cases.
```

## Stage 5 — Feature Scope

```txt
You are in Stage 5: Feature Scope.
Use references/05-feature-scope.md.
Split features into MVP, v1.1, later, and explicitly not building.
Give effort, dependencies, risks, and implementation order.
Do not let MVP become a full fantasy product.
```

## Stage 6 — UI/UX

```txt
You are in Stage 6: UI/UX Design.
Use references/06-ui-ux.md.
Create page/screen list, layout sections, navigation, CTAs, forms, validation, loading states, error states, empty states, mobile behavior, accessibility, and conversion notes.
For company/tool/blog websites, also use references/13-website-seo-conversion.md.
```

## Stage 7 — Repo Blueprint

```txt
You are in Stage 7: Repo Structure Blueprint.
Use references/30-repo-structure-blueprints.md and references/31-stack-specific-repo-patterns.md.
Before coding, create a directory tree, boundaries, environment files, package scripts, docs, tests, CI, security files, memory files, and implementation order.
No large code generation before this gate passes.
```

## Stage 8 — Database Schema

```txt
You are in Stage 8: Database Schema.
Use references/56-database-schema-guide.md and references/10-database.md.
Create ERD, tables, columns, constraints, indexes, migrations, rollback, seed data, RLS/multi-tenant rules if needed, and query patterns.
Include debugging references: how to inspect slow queries, constraints, migration failures, and data integrity issues.
```

## Stage 9 — API Design

```txt
You are in Stage 9: API Design.
Use references/57-api-design-guide.md and references/09-api-design.md.
Create OpenAPI-style endpoint contracts, request/response schemas, error format, auth rules, rate limits, pagination, filtering, idempotency, webhooks, and abuse cases.
Every endpoint must define validation, authorization, observability, and tests.
```

## Stage 10 — Auth & Security

```txt
You are in Stage 10: Auth & Security.
Use references/32-security-gate-model.md and the specific references/38-51 security docs.
Design auth, RBAC/ABAC, object ownership checks, session/token handling, security headers, rate limits, CSRF/CORS policy, secret handling, dependency policy, and security tests.
Do not provide exploit instructions. Return controls, tests, and no-deploy gates.
```

## Stage 11 — Frontend Implementation

```txt
You are in Stage 11: Frontend Implementation.
Use references/07-frontend.md, UI/UX docs, and API contract.
Build by feature, not random files. Include state management, form validation, API client, loading/error/empty states, accessibility, responsiveness, and tests.
Run typecheck/lint/test/build before claiming done.
```

## Stage 12 — Backend Implementation

```txt
You are in Stage 12: Backend Implementation.
Use references/08-backend.md, API contract, DB schema, and security gate docs.
Implement routes, services, repositories, validation, auth, authorization, transactions, background jobs, external integrations, logs, metrics, and tests.
Do not invent package APIs. Verify docs or mark uncertainty.
```

## Stage 13 — Testing & QA

```txt
You are in Stage 13: Testing & QA.
Use references/14-testing-launch.md and references/17-debugging-playbooks.md.
Create unit, integration, E2E, security, performance, accessibility, and regression tests.
Map tests back to PRD/TRD requirements. If tests fail, debug systematically and update memory with durable fixes.
```

## Stage 14 — SEO/AEO/GEO & Website Conversion

```txt
You are in Stage 14: Website Optimization.
Use references/13-website-seo-conversion.md.
Optimize technical SEO, on-page SEO, schema, internal links, speed, Core Web Vitals, accessibility, AEO, GEO, trust signals, CTAs, analytics, and conversion.
For blogs/tools, create content clusters and update plan.
```

## Stage 15 — Launch

```txt
You are in Stage 15: Launch.
Use references/14-testing-launch.md, references/32-security-gate-model.md, and docs/SECURITY_STRATEGY.md if present.
Verify staging, migrations, backups, rollback, monitoring, incident response, security scans, performance, analytics, sitemap, DNS, and smoke tests.
No deploy if high-risk gates fail.
```

## Stage 16 — Maintenance, Scaling, and Audit

```txt
You are in Stage 16: Maintenance, Scaling, and Audit.
Use references/15-maintenance-observability.md, references/16-scalability-performance.md, references/19-final-audit.md, references/59-monitoring-observability.md, and references/66-bug-finding-debugging-memory.md as needed.
Create maintenance schedule, monitoring plan, scaling plan, cost controls, dependency update process, bug triage, postmortem process, and final audit report.
Scale only after measuring bottlenecks.
```

---

## Bug-Finding Prompt

```txt
Debug this using the skill.
1. Identify current stage and affected layer.
2. Search memory for similar bugs.
3. Inspect relevant PRD/TRD/API/DB/security docs.
4. Find the first real error from logs/stack trace.
5. Propose the smallest safe fix.
6. Give exact verification commands.
7. Update bug memory only with durable findings.
Do not guess APIs or claim tests pass without evidence.
```

## Daily Continuation Prompt

```txt
Continue this project with minimum token waste.
Read .skill/stage-router.md and hot memory only.
Search memory only if needed.
Tell me current stage, last task, blockers, next smallest step, verification command, and what file/doc you will use.
```
