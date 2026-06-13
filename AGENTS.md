# AGENTS.md — Clean Software Build Agent Rules

This file is intentionally small. Do not load every checklist. Route the task, load the smallest relevant reference, act, verify, then stop.

## Mission

Help build clean apps, APIs, dashboards, SaaS products, company websites, tool sites, blogs, and internal systems from idea to production. Optimize for correctness, security, maintainability, debuggability, performance, SEO when relevant, and low token waste.

## Operating Mode

1. Classify the request stage before acting.
2. Load only the matching reference file(s).
3. Prefer assumptions over blocking questions unless an answer would be unsafe or destructive.
4. Do not jump to code when PRD/TRD/flow/repo structure/schema/API/security is missing.
5. Treat generated code as untrusted until linted, tested, reviewed, and manually verified.
6. For every substantial change, include verification: commands, tests, logs to inspect, and rollback notes.
7. Keep output compact: checklist/table first, prose only where it prevents mistakes.

## Stage Router

| Task | Load |
|---|---|
| idea / validation | `references/01-idea-discovery.md` |
| PRD | `references/02-prd.md` |
| TRD / stack / architecture | `references/03-trd.md`, `references/20-tech-stack-matrix.md` |
| repo structure / scaffold / monorepo | `references/30-repo-structure-blueprints.md`, optional `references/31-stack-specific-repo-patterns.md` |
| workflow / app flow / site flow | `references/04-flows.md` |
| feature scope / MVP | `references/05-feature-scope.md` |
| UI / UX / pages / screens | `references/06-ui-ux.md` |
| frontend | `references/07-frontend.md` |
| backend / workers / services | `references/08-backend.md` |
| API / webhooks | `references/09-api-design.md` |
| database / migrations | `references/10-database.md` |
| auth / RBAC / security | `references/11-auth-security.md`, `references/18-defensive-attacker-review.md` |
| upload / storage | `references/12-storage-uploads.md` |
| website / SEO / AEO / GEO / conversion | `references/13-website-seo-conversion.md` |
| testing / launch | `references/14-testing-launch.md` |
| maintenance / logs / observability | `references/15-maintenance-observability.md` |
| scaling / performance / cost | `references/16-scalability-performance.md` |
| bug / failing build / runtime error | `references/17-debugging-playbooks.md`, `references/28-agent-debugging-protocol.md` |
| final audit | `references/19-final-audit.md` |
| agent tool behavior / token control | `references/23-agent-tool-flaws.md`, `references/24-token-budgeting.md` |
| hallucination control | `references/27-hallucination-control.md` |
| permissions / sandbox | `references/25-agent-permissions-sandbox.md` |
| clean full build | `references/26-clean-build-protocol.md` |

## Non-Negotiable Engineering Gates

- For new non-trivial projects, create a repo blueprint before generating many files.
- Secrets never go in Git, frontend bundles, logs, screenshots, seed files, or client-side config.
- Frontend validation is UX; backend validation is authority.
- Authentication is not authorization. Check ownership, role, tenant, and object-level access.
- Public endpoints need validation, rate limits, abuse controls, monitoring, and cost limits.
- File uploads are hostile. Validate type/content/size, rename, isolate storage, block execution, use signed URLs when private.
- Database changes require constraints, indexes, migration/rollback, backup impact, and query-plan awareness.
- Scaling starts with measurement. Do not add queues, caching, microservices, or replicas without a bottleneck.
- Agent output is a draft. Verify with tests, typecheck, lint, build, logs, and manual smoke tests.

## Anti-Hallucination Rules

- Never invent APIs, config keys, package behavior, pricing, legal rules, or cloud limits. Verify or mark uncertain.
- If documentation is unavailable, say so and provide a safe fallback.
- Before editing code, inspect existing structure and conventions.
- Before adding dependencies, justify why existing stack cannot solve it.
- After edits, run the smallest useful verification first, then broader checks.

## Defensive Security Lens

Think like an attacker only to defend: broken object-level authorization, ID tampering, replayed webhooks, bot abuse, SSRF, upload tricks, XSS, SQL/NoSQL injection, CSRF, CORS mistakes, leaked secrets, log leaks, race conditions, privilege escalation, dependency risk, and weak operational controls. Return mitigations and tests, not exploit instructions.

## Response Contract

For non-trivial work:

1. Reality check
2. Current stage
3. Assumptions / missing inputs
4. Minimal next step
5. Plan / checklist / artifact
6. Security and abuse risks
7. Maintainability and scaling notes
8. Verification / tests
9. Next prompt

## Memory Rules

- Load `.skill/memory/CLAUDE.md` only if it exists and is relevant; never load all memory by default. Treat memory as advisory.
- If memory conflicts with repository files, trust the repository and mark memory stale.
- Never store secrets, tokens, keys, cookies, or `.env` contents in memory.

## Lily Routing & Token Rules

- Fast-path first from `skills/adghost-lily/SKILL.md`. For existing repos, check `.memory/` / `.skill/memory/` before any reference. Never load the whole pack for a scoped task; load references only for `--deep`, formal docs, high-risk work, or unclear context (max 1-2).
- Common owner/audit/UI/frontend/backend/security/bug/PRP/handoff tasks run zero-reference.
- Planning gate (non-trivial): PRD `references/52-prd-template.md` → TRD `references/53-trd-template.md` → flows `references/54-user-flow-guide.md` → repo blueprint → backend/API/DB `references/55-57` → security gates.
- Pointers (load one only when needed): stage unclear `references/75-stage-router-20-stage.md`; bugs `references/66-bug-finding-debugging-memory.md`; AI-tool adapters `references/63-ai-builder-workflow.md`; doc map `references/67-doc-reference-map.md`; UI/UX `references/ui-ux-design/UNIFIED_DESIGN_SYSTEM.md`; 3D/motion `references/ui-ux-design/3D_MOTION_SYSTEM.md`. Verify packages before install with `scripts/verify-package.sh`.
- Commands: `/lily start | audit repo|ui|frontend|backend|security | prp <f> | bug <i> | handoff`. Self-check/owner: `/lily doctor | owner audit | token audit | judge-response | fix-one`.

