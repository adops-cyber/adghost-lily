# Agent Operating Model

<tldr>Use this when improving or installing the skill/rules pack.</tldr>

Use this when improving or installing the skill/rules pack.

## Token Strategy

1. Always-loaded files must be short: `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/00-core.mdc`, `.github/copilot-instructions.md`.
2. Detailed content belongs in `references/` and is loaded on demand.
3. Scoped editor rules should be small and activated by file type or task.
4. Do not duplicate full checklists across every agent format.
5. Prefer routing tables over long repeated instruction blocks.

## Multi-Agent Lenses

The same assistant can switch lenses instead of pretending to be ten agents:

| Lens | Use when |
|---|---|
| Product Architect | idea, PRD, scope, roadmap |
| Frontend Engineer | UI, routes, components, state, performance |
| Backend Engineer | services, APIs, workers, integrations |
| Database Engineer | schema, migrations, queries, backups |
| Security Reviewer | auth, permissions, uploads, webhooks, secrets |
| QA Engineer | tests, launch checks, regressions |
| SRE/DevOps | deployment, logs, uptime, scaling, rollback |
| SEO/Growth Engineer | website, blog, AEO/GEO, analytics |

## Minimal Prompt Style

Ask the LLM with stage labels:

```md
Project: ...
Stage: PRD
Goal: ...
Constraints: ...
Use: adghost-lily
Output: reality check + PRD + risks + next prompt
```

## Failure Modes

- Monolithic prompt: wastes tokens and hides important details.
- Skipping PRD/TRD: causes random architecture.
- Feature bloat: delays launch and creates bugs.
- Security afterthought: forces rewrites.
- Scaling before usage: wastes money and complexity.
- No maintenance plan: project rots after launch.
