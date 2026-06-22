# 29 — Tool Adapter Map

<tldr>Use this when installing the skill into a specific AI coding tool.</tldr>

Use this when installing the skill into a specific AI coding tool.

## File Mapping

| Tool | Primary file(s) in this repo | Notes |
|---|---|---|
| Codex / AGENTS-compatible | `AGENTS.md` | keep small; detailed references are loaded manually/on demand |
| Claude Code | `CLAUDE.md`, `.claude/rules/*`, `skills/adghost-lily/SKILL.md` | use scoped rules and skill references |
| Cursor | `.cursor/rules/*.mdc` | use globs; avoid too many always-on rules |
| GitHub Copilot | `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md` | path-specific instructions for cloud agent/code review |
| Gemini CLI | `GEMINI.md` | route through AGENTS.md and references |
| Google Antigravity | `ANTIGRAVITY.md`, `AGENTS.md`, skill files | use project-scoped permissions and artifacts |
| Cline | `.clinerules/*.md` | conditional rules reduce context waste |
| Roo Code | `.roo/rules/*.md` | mirror Cline-style stage rules |
| Windsurf/Cascade | `.windsurfrules` | keep short; refer to references manually |
| Aider | `CONVENTIONS.md`, `.aider.conf.yml` | use architect mode before edit mode when scope is unclear |
| Continue | `.continue/rules/*.md` | convert standards into PR/check rules |

## Prompt

“Adapt this skill pack for [tool name]. Keep always-loaded instructions short, add scoped rules for frontend/backend/database/security/testing, and preserve the stage router.”
