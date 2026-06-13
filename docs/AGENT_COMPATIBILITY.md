# Agent Compatibility Guide

This repo supports multiple AI coding tools through separate instruction formats.

## Files

| Tool | File(s) |
|---|---|
| OpenAI Codex-style agents | `AGENTS.md`, `.codex/skills/adghost-lily/SKILL.md` |
| Claude Code | `CLAUDE.md`, `.claude/rules/`, `.claude/skills/adghost-lily/SKILL.md` |
| Claude Skills | `skills/adghost-lily/SKILL.md` |
| Cursor | `.cursor/rules/*.mdc`, `.cursor/skills/adghost-lily/SKILL.md` |
| GitHub Copilot | `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md` |
| Gemini CLI-style agents | `GEMINI.md` |
| Windsurf | `.windsurfrules` |
| Cline | `.clinerules/base.md` |
| MCP | `mcp/` starter template |

## Design

- Root files are compact and always safe to load.
- Detailed lifecycle knowledge lives in `references/`.
- Scoped rules reduce token usage by only activating on relevant files/tasks.
- All tools share the same operating model: stage routing, engineering gates, defensive security, verification.

## Installation Strategy

Use root files for repo-wide behavior. Use scoped rules when the tool supports them. Use the skill folder when the tool supports Agent Skills.
