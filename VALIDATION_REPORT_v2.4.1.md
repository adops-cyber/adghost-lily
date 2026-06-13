# Validation Report — AdGhost Lily v2.4.1 Security Enforcement

## Purpose

v2.4.1 makes security enforced and readable: one consolidated, owner-friendly security verdict that blocks deploy on real risk, built on Lily's existing defensive scanners.

## Changes validated

- Added `/lily secure` + `scripts/security-gate.py`. Aggregates six scanners (secrets, dependencies, code patterns, auth, SSRF, file upload) into: security score, verdict, risk level, blockers, next action. `--strict` exits non-zero on findings; Secrets/Auth are critical. Verified: report mode -> exit 0; `--strict` with a flagged scanner -> exit 1.
- Added `references/95-security-enforcement.md` (owner security scorecard, enforced rule, non-negotiable gates, defensive boundary).
- Wired into the Definition of Done in `SKILL.md`: security-sensitive changes are not "done" until `/lily secure` passes or findings are reviewed; never claim "secure" without proof.
- Pre-commit (`.hooks/pre-commit.sh`) now runs `verify-changes.py --quick`; `LILY_APP_DIR` enables `security-gate.py --strict` on app source.
- CI (`security-gates.yml`) adds a consolidated security-gate report step.
- New command added to the tight command table and stage router across all four `SKILL.md` copies; documented in `docs/LILY_COMMANDS.md`.
- Version bumped to `2.4.1-security-enforcement`.

## Validation checklist

- Python compile (security-gate): pass
- security-gate.py report mode: pass (exit 0); --strict: exits non-zero on findings
- Existing scanners run (secrets/deps/code/auth/ssrf clean; file-upload flags only Lily's own infra false positives)
- check-token-budget.py: pass (under cap)
- check-lily-install.py (doctor): pass (100/100, copies identical, version consistent)
- check-command-contracts.py / check-token-behavior.py: pass
- Four SKILL.md copies byte-identical: pass

## File-upload false positives — fixed

- The `raw_upload_saved` pattern was over-broad (any write whose path variable contained "file" matched). It now requires a real upload signal (`req.file/files/body`, `upload`, `multipart`, `.buffer`, `multer`, `formidable`); the scanner skips its own source and Lily's teaching/tooling dirs.
- Verified: genuine dangerous writes (`fs.writeFileSync(dest, req.file.buffer)`, writing upload data to a webroot) still flag HIGH (exit 1); safe internal JSON writes do not. `security-gate.py --strict` now reports 100/100 on the pack.

## Note

- Enforcement is real at the script/exit-code/CI/pre-commit level; in-session adherence is reinforced by `SKILL.md` rules, the Definition of Done, and `/lily judge-response`.

## Release verdict

v2.4.1 is the security-enforcement release. Security is now a single readable verdict that can block deploy, wired into the Definition of Done so the AI cannot claim "secure" without proof.
