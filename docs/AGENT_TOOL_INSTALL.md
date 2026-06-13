# Agent Tool Install Guide

## Codex / AGENTS-compatible

Use `AGENTS.md` at repo root. Keep it short. Put detailed stage docs in `references/`.

## Claude Code

Use `CLAUDE.md`, `.claude/rules/*`, and `skills/adghost-lily/SKILL.md`. Use hooks/scripts for hard enforcement.

## Cursor

Use `.cursor/rules/*.mdc`. Keep only `00-core.mdc` always-on. Other rules should be scoped by domain or description.

## GitHub Copilot

Use `.github/copilot-instructions.md` for repo-wide guidance and `.github/instructions/*.instructions.md` for path-specific guidance.

## Gemini CLI

Use `GEMINI.md`. Keep it compact and route to `AGENTS.md`.

## Antigravity

Use `ANTIGRAVITY.md` as the safety profile. Keep terminal/browser commands manual-approval by default. Require artifacts.

## Cline / Roo

Use `.clinerules/*.md` and `.roo/rules/*.md`. Prefer conditional/path rules.

## Windsurf

Use `.windsurfrules`. Keep it short and point to references.

## Aider

Use `CONVENTIONS.md` and `.aider.conf.yml`. Start in architect/planning mode before broad edits.

## Continue

Use `.continue/rules/*.md` for standards and PR checks.
