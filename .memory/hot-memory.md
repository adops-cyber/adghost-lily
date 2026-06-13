# Working Memory: AdGhost Lily (skill pack)

> Primary AI memory. Read this FIRST every session. Append after every task. No secrets.

## Current State
- Stage: maintenance / self-improvement of the Lily skill pack itself.
- Active task: making "beast mode" actually work (real memory + forced expert references).
- Last session: 2026-06-14 — reworked SKILL.md, added Agentic Coding Loop, comprehensive `audit repo`, auto-chain rule, init-memory.ps1, bootstrapped `.memory/`.

## Tech Stack
- This repo is a prompt/skill pack: Markdown rules + Python scanners + bash/PowerShell scripts. No app runtime.
- Scripts: `scripts/*.py` (scanners, doctor, verify), `scripts/*.sh` (bash, do NOT run on Windows), `scripts/init-memory.ps1` (Windows memory bootstrap).

## Key Commands
- Doctor: `python scripts/check-lily-install.py`
- Memory init (Windows): `pwsh scripts/init-memory.ps1`
- Security gate: `python scripts/security-gate.py --dir <app>`
- Verify: `python scripts/verify-changes.py`

## Decisions (most recent first)
- 2026-06-14: Added subagent orchestration + surfaced 12 personas. Registry `templates/lily-agents.json` (12 personas, 7 subagents, 2 orchestrations), validated by `scripts/check-agents.py`. Rule: read-only audits fan out in parallel; writes serialized. Host IDE does the spawning; Lily supplies the recipe. Personas already existed in `references/84` but were not surfaced in SKILL — now they are.
- 2026-06-14: `scripts/setup-hooks.py` auto-detects the right Python token per OS (`python3` not on Windows; `python` not on mac) and regenerates the 3 hook configs. Run once per machine. Verified: Windows -> `python`.
- 2026-06-14: Auto-journal via `scripts/lily-journal.py` wired to hooks in all 3 IDEs (Cursor `.cursor/hooks.json`, Claude `.claude/settings.json`, Antigravity `.agents/hooks.json`). Writes every edit/command to `.memory/session-journal.md`. Cross-platform Python; use `python3` on mac/Linux. Verified live (Cursor hook fired during file writes).
- 2026-06-14: Single enforced "Lily Execution Form" is the default output (Mode/Goal/Context/Work/Verification/Risk/Next/Memory). Checkable via `scripts/check-execution-form.py` — FAILs any "done/secure" claim without Verification.
- 2026-06-14: Memory is agent-driven via `.memory/hot-memory.md` (file tools), NOT bash scripts, so it works cross-platform.
- 2026-06-14: `/lily audit repo` = comprehensive (security+frontend+backend+ui+docs+code), auto-chains read-only scans, no mid-audit prompts.
- 2026-06-14: SKILL.md kept at ~5k tokens; depth stays in references loaded on demand.

## Known Bugs / Risky Files
- Bash memory automation (`scripts/memory/*.sh`, `ai-session-startup.sh`, pre-commit hook) does NOT run on Windows/PowerShell. Use file-tool memory + `init-memory.ps1` instead.
- 4 SKILL.md copies (`skills/`, `.claude/`, `.cursor/`, `.codex/`) MUST stay byte-identical or `/lily doctor` fails.

## Next 3 Tasks
1. DONE 2026-06-14: Boot Sequence now reads memory + forces one expert reference per domain.
2. (Optional) PowerShell parity for save-session-handoff so end-of-session memory writes can be one command.
3. (Optional) Bump version 2.4.1 -> 2.5.0 across VERSION + README + 4 headings.
