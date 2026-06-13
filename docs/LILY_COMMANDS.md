# Lily Commands

Use these as plain text in Claude Code, Cursor, Codex, Copilot, Cline, Roo, Continue, Windsurf, Antigravity-style builders, or normal chat.

## Token-saving rule

Lily should use the command fast-path first. For existing repos, Lily must check memory before references:

```txt
.memory/ → .skill/memory/ → latest handoff/session → README/architecture summary → reference file only if needed
```

Common commands below should work without loading reference files unless you add `--deep`.

## Best commands for non-technical users

```txt
/lily doctor
/lily owner audit
/lily token audit
/lily judge-response
/lily fix-one
/lily audit repo --simple --no-fix
/lily audit ui --simple --no-fix
/lily audit security --simple --no-fix
/lily bug <issue> --diagnose-first
/lily handoff
/lily next
```

Expected output should be simple: score, good/bad/risky, top fixes, next action. See `docs/FOR_NON_TECHNICAL_OWNERS.md`.

## Self-check and quality commands

```txt
/lily doctor          Is Lily installed correctly? (scripts/lily-doctor.sh)
/lily owner audit     Strict scorecard: score, verdict, top 5, risk, next action, fix now?
/lily token audit     Detect token waste in the session.
/lily judge-response  Score any AI response (paste it). Good/OK/Bad + reason + next.
/lily fix-one         Fix only the single top approved issue, smallest safe change.
```

## Enforced quality commands (v2.4.0+)

```txt
/lily gate <feature>  Spec -> plan -> tasks gate. Code is blocked until all three exist.
                      (scripts/check-spec-gate.py <feature> --enforce)
/lily verify          Run the project's own lint/typecheck/tests/build and show proof.
                      (scripts/verify-changes.py [--quick])
/lily secure          One security verdict: secrets, deps, auth, SSRF, uploads, code patterns.
                      (scripts/security-gate.py --dir <app-source> [--strict])
```

Enforced rules: non-trivial features must pass `/lily gate` before code; nothing is "done" without `/lily verify` output; security-sensitive changes are not "done" until `/lily secure` passes; no claim of passing tests or "secure" without proof. Low-token execution rules: `references/92-agent-efficiency.md`.

No-Overwhelm rule: with `--simple` or owner mode, max 5 issues, no deep theory, always one next action.

## Core commands

```txt
/lily start
/lily start existing-repo
/lily owner audit
/lily audit repo
/lily audit backend
/lily audit frontend
/lily audit ui
/lily audit security
/lily prd
/lily trd
/lily flow
/lily repo
/lily prp <feature>
/lily execute-prp <feature>
/lily redesign <screen>
/lily bug <issue>
/lily test <scope>
/lily memory <action>
/lily package verify <name>
/lily handoff
/lily final-audit
```

Alias:

```txt
/al audit ui
/al owner audit
/al bug login 500
```

## Safety defaults

- audit = read-only
- owner audit = read-only + simple output
- bug = diagnose first
- PRP = plan only
- execute-prp = apply only after approval
- package add = verify first
- auth/database/deploy/secrets changes = approval required

## When references are allowed

Load references only when:

```txt
--deep is requested
formal PRD/TRD/API/DB docs are requested
security/auth/database/deploy risk is high
memory is missing or stale
repo evidence is unclear
cross-domain planning is required
```

