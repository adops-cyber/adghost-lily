# Security Enforcement (Don't Get Hacked)

<tldr>Command: /lily secure</tldr>

Command: `/lily secure`

Purpose: give one clear security verdict for a project, and block deploy on real risk. Defensive only - detect and fix risks, never exploit.

## How to run

```bash
python3 scripts/security-gate.py --dir .          # owner report (exit 0)
python3 scripts/security-gate.py --dir src --strict   # CI/pre-commit on a real app (exit 1 on findings)
```

It runs Lily's seven scanners and aggregates them:

```txt
Secrets          check-secrets-patterns.py
Dependencies     check-dependencies-security.py
Code patterns    check-security.py
Auth             check-auth-security.py
SSRF             check-ssrf-risk.py
File upload      check-file-upload-security.py
Advanced threats check-advanced-threats.py
```

`Advanced threats` (critical) covers SSTI, ReDoS, LPDoS (long-password/body-size DoS), NoSQL/SQL injection, clipboard misuse, replay-protection gaps on webhooks/payments, and env leak (frontend-public secrets, env in logs, committed `.env`). Each finding prints a one-line fix.

Point `--dir` at your app source (e.g. `src`, `app`, `server`). Scanning Lily's own pack files produces false positives on teaching/infra files.

## Owner security scorecard (output contract)

```txt
Security score: __/100
Verdict: Secure to proceed / Minor issues / Fix before deploy / Do not deploy
Risk level: Low / Medium / High / Critical
Blockers: <scanner names or none>
Top fix: <single most important fix>
Next action: <one step>
```

`Secrets` and `Auth` are critical scanners: if either flags, risk is `Critical` and deploy is blocked.

## Enforced rule (Definition of Done addition)

```txt
Security-sensitive changes (auth, sessions, uploads, payments, public endpoints,
secrets, DB access, external calls) are not "done" until /lily secure passes for
that area, or every finding is reviewed and justified.
Never claim "secure" without the security-gate output.
```

## Non-negotiable security gates (always apply)

- Secrets never in Git, frontend bundles, logs, screenshots, seed files, or client config.
- Authentication is not authorization: check ownership, role, tenant, object-level access.
- Public endpoints need validation, rate limits, abuse controls, monitoring, cost limits.
- Uploads are hostile: validate type/content/size, rename, isolate storage, block execution, signed URLs when private.
- Validate and parameterize all input (no SQL/NoSQL/command injection); escape output (no XSS).
- Lock down CORS, CSRF, and SSRF (allowlist outbound, no user-controlled URLs to internal services).
- Verify and rate-limit webhooks; check signatures and replay windows.
- Keep dependencies patched; fail CI on high/critical advisories.

Deep dives: `references/11-auth-security.md`, `references/18-defensive-attacker-review.md`, `references/32-security-gate-model.md`, `references/38-security-hardening-guide.md`.

## Where it runs

```txt
/lily secure            owner report any time
pre-commit              secret scan blocks; add security-gate --strict on app source
CI (security-gates.yml) runs all scanners on every PR/push
```

## Boundary

Output risks, mitigations, tests, and monitoring only. Never produce instructions for unauthorized access, credential theft, exploit execution, persistence, or bypassing production controls.
