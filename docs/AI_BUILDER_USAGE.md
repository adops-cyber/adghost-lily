# AI Builder Usage Guide

## One-Line Start Prompt

```txt
Use Lily. Read the stage router, load only the current stage reference, keep memory usage compact, and guide me one stage at a time.
```

## For Claude Code

Use `CLAUDE.md`, `.claude/rules/*`, and `skills/adghost-lily/SKILL.md`.

## For Cursor

Use `.cursor/rules/*.mdc`. Keep `alwaysApply` rules short; use scoped rules for frontend, backend, DB, security, planning, and memory.

## For Antigravity

Use `ANTIGRAVITY.md` plus `AGENTS.md`. Keep autonomous actions behind permission gates: package installs, migrations, auth/security changes, deploys, and destructive file operations require confirmation.

## For Codex / AGENTS.md

Use `AGENTS.md` as the root router. Do not put long manuals in root instructions.

## Correct Builder Behavior

1. Stage route.
2. Load one reference.
3. Produce artifact/patch.
4. Verify.
5. Update memory only if durable.
6. Stop with next prompt.

## Bad Builder Behavior

- Reads every file.
- Starts coding before PRD/TRD/flows/repo blueprint.
- Adds dependencies without justification.
- Claims tests pass without running them.
- Uses memory as authority even when repo disagrees.

## v2.3.2 Token-Saving Rule

Fast-path first. For existing repos, check `.memory/` / `.skill/memory/` before loading references. Common owner/audit/UI/backend/frontend/security/bug/PRP/handoff tasks should run from `skills/adghost-lily/SKILL.md` without reference files unless `--deep`, formal docs, high-risk work, or unclear context requires one.

