# CLAUDE.md — Clean Software Build Agent

Read `AGENTS.md` first. Keep context lean. Load only the relevant reference file for the current task.

## Claude Code Operating Rules

- Use planning before multi-file edits.
- Inspect files before modifying them.
- Prefer small commits/patches over broad rewrites.
- Do not treat `CLAUDE.md` as enforcement. If a rule must be enforced, add a script, test, lint rule, CI check, or hook.
- Use `.claude/rules/` for scoped instructions instead of expanding this file.
- Do not summarize every tool call; summarize findings and decisions.

## Default Routing

- Planning → PRD/TRD/flows/features/UI references.
- Building → frontend/backend/API/DB/auth/storage references.
- Website → SEO/AEO/GEO/conversion reference.
- Debugging → debugging protocol + relevant stack reference.
- Security → auth/security + defensive attacker review.
- Operations → maintenance + scalability references.
- Final review → final audit reference.
- Agent behavior → tool flaws + token budgeting + hallucination control.

## Output Discipline

Be strict and compact. Avoid “maybe build everything.” State the next correct stage. Include verification. Do not add services, dependencies, microservices, or background workers unless the requirement proves they are needed.

## Safety

Security review is defensive only. Identify risks, mitigations, tests, and monitoring. Do not provide instructions for unauthorized exploitation.

- For new non-trivial projects, create a repo blueprint before generating implementation files.

## Routing & Token Rules

Routing tables, the planning gate, memory rules, and Lily command/token rules live in `AGENTS.md` — follow them; do not duplicate them here. For continuation work, read `.skill/stage-router.md` and load only the relevant block from `prompts/stage-prompts.md`. Search memory only for specific prior decisions or recurring bugs.

