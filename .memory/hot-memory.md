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
- 2026-06-14 (CRITICAL FIX): IDE hooks were SILENTLY BROKEN. Real Cursor payload arrives on stdin with a UTF-8 BOM (bytes EF BB BF); `sys.stdin.read()` decoded it as cp1252 'ï»¿' so `json.loads` failed → every real hook logged a bare event with NO file/tool, and the per-edit security scan NEVER fired. Fix in `lily-journal.py`: read `sys.stdin.buffer` + decode `utf-8-sig`. Verified on real payload: journal now shows `tool=Edit <file>` + `!! SECURITY` note, and a live Cursor fire captured `tool=Write lily-journal.py`. This was the #1 "make it actually work" bug. Real Cursor payload keys: top-level `file_path` (afterFileEdit), `tool_name`+`tool_input.file_path` (postToolUse), `hook_event_name`, `cursor_version`.
- 2026-06-14: Wired enforcement into multi-agent orchestration (`templates/lily-agents.json`, now 8 subagents). Added `enforce-secure-edit` subagent (read-only, parallel_safe, runs `secure-edit-check.py .`, gate:true). `feature-build` now sequences audit→apply-fix→enforce-secure-edit→verify-changes→audit-security with explicit `gates` + `done_when` (ALL gates exit 0, else loop to serial apply-fix) + `token_rules`. Added top-level `enforcement` + `token_rules`. SKILL orchestration section adds "Done gate (enforced)" + "Token-lean" rules (subagents only for separable scopes, memory-first, ≤1 ref, compact ranked return, gates run once at end, per-edit/pre-commit are harness-run = 0 model tokens). check-agents OK, doctor 100, copies identical. validator tolerates extra fields (only required-field/parallel-safety checks).
- 2026-06-14: Made secure-coding ENFORCED + executable (not just docs). New `scripts/secure-edit-check.py` (file/dir → exit 1 on HIGH vuln/secret; reuses secrets+code-patterns+advanced-threats). Made `check-security.py` + `check-advanced-threats.py` single-file capable. Wired into `lily-journal.py` so every edited code file is auto-scanned WHILE writing (stderr warning + journal note, fail-open). `setup-hooks.py` now also installs a git pre-commit that BLOCKS committing vulnerable/secret code (`--no-verify` to override). Carve-out: secure-edit-check skips `scripts/check-*`/`secure-edit-check.py` (they hold pattern strings) — confirmed real app vuln still blocked, Lily scanners pass, gate 100, doctor 100. SKILL ×4 updated (toolchain row, Auto-journal "enforced" para, Definition of Done).
- 2026-06-14: Added write-time secure-coding ruleset `references/96-secure-coding-rules.md` (12 always-on rules + threat→DO/DON'T table mapping the 7 scanners, incl. SSTI/ReDoS/LPDoS/NoSQL-SQL/clipboard/replay/env-leak/SSRF/IDOR/crypto/deps). Prevention, not just post-hoc scan. Wired into SKILL: Agentic Coding Loop "Secure by default" step, Code Fast-Path pointer, Stage Router row. Synced 4 SKILL copies; doctor 100. Existing 38-hardening-guide/73-gates are review checklists; 96 is the as-you-type ruleset.
- 2026-06-14: Added 7th security scanner `scripts/check-advanced-threats.py` (critical) wired into `security-gate.py` + `_script_for`. Covers SSTI, ReDoS (nested-quantifier; no-whitespace rule avoids `(a+b)+c` FP), LPDoS (unbounded bcrypt/body parser), NoSQL/SQL injection, clipboard misuse, replay gaps (file-level: webhook/payment keyword w/o signature/nonce/timestamp/idempotency), env leak (frontend-public secrets, env-in-logs, committed `.env`). Each finding prints a fix line. Tested: 8/8 classes caught, clean repo passes, doctor 100. Synced 4 SKILL copies + README + ref95.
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
