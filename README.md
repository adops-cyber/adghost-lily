# Lily — Built by AdGhost · v3.4.0

> Self-Improving Engine + Specialized Results + Ingestion.
> Short prompt name: **Lily**. Ultra-short alias: **AL**. Legacy name: **AdGhost Lily**. Package id: `adghost-lily`.

A portable AI builder operating system for Claude Code, Cursor, Codex/AGENTS, Copilot, Antigravity-style agents, Windsurf, Cline, Roo, Continue, and chat LLMs.

## What it does
It guides software projects from idea to production with low-token scoped references, persistent memory, clean repo structure, PRD/TRD discipline, UI/UX design rules, security gates, testing, debugging, launch, maintenance, scaling, and final audit.

## Start here
- Human setup: `docs/START_HERE.md`
- Non-technical owners: `docs/FOR_NON_TECHNICAL_OWNERS.md`
- Lily Doctor (self-check): `docs/LILY_DOCTOR.md`
- Command guide: `docs/LILY_COMMANDS.md`
- Existing repos: `docs/FOR_EXISTING_REPOS.md`
- File purpose manifest: `docs/FILE_PURPOSE_AND_USAGE_V2_3.md`
- Stage router: `references/75-stage-router-20-stage.md`

## Core rule
Root files route. Reference files teach. Memory recalls. Scripts verify. Do not load everything.

## Install
Drop Lily into any repo (Claude Code · Cursor · Codex · Antigravity · Copilot · Windsurf · Cline · Roo · Continue):

```bash
npx adghost-lily                       # copies the skill into your repo (won't overwrite your config)
python scripts/setup-hooks.py          # wire journal + security hooks (once per machine)
python scripts/check-lily-install.py   # verify the install (expect 100/100)
```

Then type `/lily` (or `/al`) in your AI IDE.

## Quick commands
```txt
/lily audit repo        Full read-only audit, grouped by severity.
/lily fix-one           Fix the single highest-priority issue (smallest safe diff).
/lily secure            One security verdict (7 scanners).
/lily verify            Run the project's real lint/typecheck/tests/build.
/lily prp <feature>     Plan a feature before writing code.
```

## Latest version
`3.4.0`


## v2.4.1 Security Enforcement

One clear security verdict so the app does not get hacked:

```txt
/lily secure   Runs secrets, dependency, code-pattern, auth, SSRF, and upload scanners
               -> Security score, verdict, risk, blockers, next action.
```

- `scripts/security-gate.py --dir <app-source> [--strict]` aggregates the seven scanners (incl. advanced threats: SSTI/ReDoS/LPDoS/NoSQL-SQL injection/clipboard/replay/env-leak) into one owner-friendly scorecard; `--strict` blocks deploy on findings (Secrets/Auth = Critical). `references/95-security-enforcement.md`.
- Wired into the Definition of Done: security-sensitive changes are not "done" until `/lily secure` passes; never claim "secure" without proof.
- Pre-commit now runs `verify-changes.py --quick`; set `LILY_APP_DIR` to enforce the full security gate on your app source.


## v2.4.0 Enforced Quality (Beast Mode)

Clean, debuggable, error-free builds with less token waste and enforced (not just instructed) quality:

```txt
/lily gate <feature>  Spec -> plan -> tasks gate. Code is BLOCKED until all three exist.
/lily verify          Runs the project's own lint/typecheck/tests/build and shows proof.
```

- Enforced verification: `scripts/verify-changes.py` auto-detects Node/Python and runs the real checks; nothing is "done" without its output. `references/94-enforced-verification.md`.
- Enforced spec gate: `scripts/check-spec-gate.py` blocks code until spec + plan + tasks exist. `references/93-spec-task-gate.md`.
- Low-token agent execution (Minimize-Cursor-Cost method): answer-first, diffs not rewrites, no re-reads, search-before-read, scope guard. `references/92-agent-efficiency.md` + always-on rule `.cursor/rules/35-agent-efficiency.mdc`.
- Enforced anti-hallucination: no claim of passing tests/build without proof; unknowns marked, not invented.


## v2.3.3 Owner & Doctor Upgrade

Make Lily self-checking, owner-friendly, and measurable. New commands:

```txt
/lily doctor          Check if Lily is installed correctly (scripts/lily-doctor.sh).
/lily owner audit     Strict scorecard: score, verdict, top 5, risk, cost, next action, fix now?
/lily token audit     Detect token waste in the session.
/lily judge-response  Score any AI response (paste it): Good/OK/Bad + reason + next.
/lily fix-one         Fix only the single top approved issue, smallest safe change.
```

Non-technical owners: see `docs/FOR_NON_TECHNICAL_OWNERS.md`. No-Overwhelm rule: with `--simple`/owner mode, Lily shows max 5 issues, skips deep theory, always gives one next action.


## v2.3.2 Zero-Reference Fast Paths

Common owner/audit/bug/PRP/handoff commands now run directly from `SKILL.md` without loading reference files by default. Existing repos must check `.memory/` / `.skill/memory/` before loading any reference file. This is designed to save tokens and make Lily easier for non-technical users.

Recommended first commands:

```txt
/lily owner audit
/lily audit repo --simple --no-fix
/lily audit ui --simple --no-fix
/lily bug <issue> --diagnose-first
/lily handoff
```

## v2.3 Execution Router

Lily now includes execution contracts, PRP feature execution, existing repo maps, permission policies, personas, CI quality checks, golden tests, example runs, and the `/lily` / `/al` command layer.

Start with:

```txt
/lily start
/lily audit repo
/lily audit ui
/lily prp <feature>
/lily bug <issue>
/lily handoff
```

Low-token rule: fast-path first, check `.memory/` before references, use zero-reference answers for common tasks, and never load the whole pack for a scoped task.
