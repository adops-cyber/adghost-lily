# Stage Prompt System

<tldr>Use prompts/stage-prompts.md as the human-facing prompt library.</tldr>

Use `prompts/stage-prompts.md` as the human-facing prompt library. Use this reference as the agent rule.

## Rules

- Stage prompts are commands, not conversation history.
- Do not load all stage prompts into context. Load the current stage block only.
- Stage prompts must reference the matching docs.
- PRD/TRD/API/DB/security artifacts must include verification criteria.
- Bug fixing must reference the relevant design docs before changing code.

## Stage Prompt Loading

| Stage | Prompt Block | Main Docs |
|---|---|---|
| 1 | Idea Validation | `references/01-idea-discovery.md` |
| 2 | PRD | `references/52-prd-template.md` |
| 3 | TRD | `references/53-trd-template.md` |
| 4 | Flows | `references/54-user-flow-guide.md` |
| 7 | Repo | `references/30-repo-structure-blueprints.md`, `references/31-stack-specific-repo-patterns.md` |
| 8 | DB | `references/56-database-schema-guide.md`, `references/10-database.md` |
| 9 | API | `references/57-api-design-guide.md`, `references/09-api-design.md` |
| 10 | Security | `references/32-security-gate-model.md`, `references/38-51*.md` |
| 13 | Testing | `references/14-testing-launch.md`, `references/17-debugging-playbooks.md` |
| 16 | Maintenance/Scaling | `references/15-maintenance-observability.md`, `references/16-scalability-performance.md` |
