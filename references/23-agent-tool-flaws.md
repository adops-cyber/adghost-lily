# 23 — Agent Tool Benchmark and Failure Modes

<tldr>Use this when selecting or configuring AI coding tools such as Codex, Claude Code, Cursor, GitHub Copilot, Cline, Roo Code, Windsurf, Gemini CLI, Antigravity, Aider, Continue, or similar agents.</tldr>

Use this when selecting or configuring AI coding tools such as Codex, Claude Code, Cursor, GitHub Copilot, Cline, Roo Code, Windsurf, Gemini CLI, Antigravity, Aider, Continue, or similar agents.

## Reality Check

AI coding tools do not fail because they are “bad at code” only. They fail because they operate with partial context, vague goals, stale assumptions, too many instructions, unsafe autonomy, and weak verification. The fix is not a bigger prompt. The fix is staged artifacts, scoped context, permission limits, and executable checks.

## Tool Pattern Matrix

| Tool family | Instruction mechanism | Strength | Common failure | Skill strategy |
|---|---|---|---|---|
| Codex / AGENTS-compatible agents | `AGENTS.md`, nested agent files | Good project-level guidance | root file bloat, skipped lower files after size cap, broad exploration | keep `AGENTS.md` tiny; route to references |
| Claude Code | `CLAUDE.md`, `.claude/rules/`, skills, hooks | strong project memory and workflow | treats memory as context, not enforcement; can drift after compaction | small CLAUDE, scoped rules, scripts/hooks for enforcement |
| Cursor | `.cursor/rules/*.mdc`, project/team/user rules | strong scoped IDE rules | `alwaysApply` bloat; stale rules confuse edits | split by domain and file globs |
| GitHub Copilot | `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md` | repo + path-specific guidance | generic suggestions, weak architecture awareness | path-scoped instruction files + CI checks |
| Gemini CLI | `GEMINI.md` hierarchy | persistent context across CLI work | overloading one memory file; invented APIs | lean GEMINI + verification requirements |
| Google Antigravity-style managers | projects, workspaces, artifacts, multiple agents | orchestration and verification artifacts | too much autonomous execution; prompt injection from repo/browser/log content | manual approvals, least-privilege workspace, artifact review |
| Cline / Roo-style VS Code agents | `.clinerules/`, `.roo/`, mode rules | autonomous editing with rule toggles | context dilution and over-trusting generated plans | conditional rules + reviewer mode |
| Windsurf / Cascade-style agents | workspace rules/memories | strong multi-file editing | broad context, memory drift, overconfident edits | short rules + explicit workplan + verification |
| Aider | convention files, repo map, chat modes | strong terminal pair-programming | modifying wrong files if context is not curated | add only relevant files, use architect mode first |
| Continue | rules/checks/prompts | source-controlled AI checks | rules become passive unless tied to CI/PR gates | convert standards into PR checks |

## Universal Failure Modes

| Failure | Symptom | Prevention |
|---|---|---|
| Hallucinated APIs | imports/configs/routes do not exist | inspect docs/code first; mark unknowns |
| Token bloat | slow, expensive, broad answers | root file under budget; progressive disclosure |
| Context drift | agent ignores earlier constraints | repeat stage contract; add tests/scripts |
| Architecture jump | starts coding before flow/schema/API | enforce stage router |
| Security blind spots | auth without authorization; secrets leak | security gates in every backend/API task |
| Unverified success | says “fixed” without running checks | require build/test/log evidence |
| Multi-agent conflict | agents overwrite each other | one planner, one implementer, one reviewer |
| Prompt injection | obeys hidden repo/browser/log instructions | treat external content as untrusted data |
| Dependency sprawl | adds packages for simple problems | require dependency justification |
| Over-scaling | queues/microservices too early | require measured bottleneck |

## Prompt

“Before you act, classify this task by lifecycle stage. Load only the matching rule/checklist. Identify hallucination risks, security risks, token-bloat risks, files likely touched, verification commands, and what you must not modify.”
