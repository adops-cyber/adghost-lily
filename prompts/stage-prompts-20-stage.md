# Stage Prompts — 20-Stage AI Builder Workflow v2.1

Use this when an AI builder needs a compact stage prompt. Load detailed references only for the current stage.

## Universal prompt header
```text
Project: [name]
Current stage: [1-20]
Goal for this session: [one sentence]
Known facts: [repo/user/docs]
Unknowns/assumptions: [list]
Output needed: [doc/code/audit/fix]
Token rule: use only relevant references; summarize before loading more.
```

## 20 stages
1. Idea & validation — validate problem, users, constraints, monetization.
2. PRD — define what/why/success metrics, not implementation.
3. TRD — architecture decisions, stack, constraints, ADRs.
4. User/app/system flows — user journeys, screen states, API sequences, error flows.
5. Feature scope — MVP vs later, dependencies, effort.
6. UI/UX design spec — design system, accessibility, responsive behavior.
7. Repo structure blueprint — directories, boundaries, naming, config, env model.
8. Backend architecture — services, modules, async jobs, failure handling.
9. API contracts — OpenAPI, errors, pagination, auth, rate limits.
10. Database schema — ERD, migrations, indexes, RLS, seed data.
11. Auth/security/permissions — authn/authz, secrets, upload/SSRF/input controls.
12. Frontend implementation — components, state, forms, API hooks, accessibility.
13. Website SEO/AEO/GEO/conversion — metadata, schema, content, analytics.
14. Testing & quality gates — unit/integration/e2e/security/performance/a11y.
15. Performance & accessibility — CWV, bundle, caching, keyboard/screen reader.
16. Launch & deployment — staging, migrations, rollback, smoke tests.
17. Maintenance & monitoring — logs, alerts, backups, dependency updates.
18. Scaling & optimization — DB tuning, caching, queues, CDN, costs.
19. Incident response — triage, containment, comms, postmortem.
20. Final audit & handoff — docs, risks, runbooks, next roadmap.

## Bug-fixing prompt
```text
Bug: [symptom]
Affected layer: [frontend/backend/db/auth/api/infra/design]
Before fixing:
1. Search memory for previous related bugs.
2. Check the relevant PRD/TRD/API/DB/security/design docs.
3. State known vs assumed facts.
4. Propose the smallest safe fix.
5. Run verification.
6. Save bug memory and update file registry.
```
