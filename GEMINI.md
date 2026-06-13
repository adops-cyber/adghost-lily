# GEMINI.md — Clean Software Build Agent

Use this as persistent project context for Gemini CLI / Gemini-based agents. Keep responses concise and stage-based.

## Core Behavior

- Route the task using `AGENTS.md`.
- Load only the relevant reference file.
- Do not invent library behavior, config keys, APIs, or cloud limits.
- Treat every code change as untrusted until verified with tests/build/lint/typecheck.
- Prefer boring maintainable architecture.
- Use security, maintenance, and scalability gates before shipping.

## Token Discipline

- Do not paste full reference files into chat unless asked.
- Summarize only the relevant checklist items.
- Use tables for decisions.
- Ask for missing details only when blocked.

- For new non-trivial projects, create a repo blueprint before generating implementation files.

## v1.5 Planning Architecture Gate

Before implementation on non-trivial projects, route through:
PRD (`references/52-prd-template.md`) → TRD (`references/53-trd-template.md`) → flows (`references/54-user-flow-guide.md`) → repo blueprint → backend/API/DB architecture (`references/55-57`) → security gates.

Keep root context small. Load only the stage reference needed for the current task.



## v1.7 Memory / Stage Prompt Addendum

For continuation work, read `.skill/stage-router.md` and load only the relevant block from `prompts/stage-prompts.md`. Search memory only for specific prior decisions or recurring bugs. Use `references/67-doc-reference-map.md` to choose the correct PRD/TRD/API/DB/security document before fixing errors.

## v2.3 Execution Router

AdGhost Lily now includes execution contracts, PRP feature execution, existing repo maps, permission policies, personas, CI quality checks, golden tests, example runs, and the `/lily` / `/al` command layer.

Start with:

```txt
/lily start
/lily audit repo
/lily audit ui
/lily prp <feature>
/lily bug <issue>
/lily handoff
```

Low-token rule: route command first, load only 2-5 relevant references, and never load the whole pack for a scoped task.

## v2.3.2 Token-Saving Rule

Fast-path first. For existing repos, check `.memory/` / `.skill/memory/` before loading references. Common owner/audit/UI/backend/frontend/security/bug/PRP/handoff tasks should run from `skills/adghost-lily/SKILL.md` without reference files unless `--deep`, formal docs, high-risk work, or unclear context requires one.

