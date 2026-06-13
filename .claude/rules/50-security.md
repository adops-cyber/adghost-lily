---
description: Defensive security review rules for auth, authorization, secrets, uploads, SSRF, XSS, injection, CSRF, CORS, webhooks, bots, logs, and abuse cases.
alwaysApply: false
---

# Defensive Security Rules

Think adversarially only to defend. Return risks, mitigations, tests, and monitoring. Do not provide unauthorized exploitation steps.

Review: ID tampering, broken object-level authorization, privilege escalation, weak sessions, token leakage, SSRF, XSS, SQL/NoSQL injection, CSRF, CORS misconfig, upload bypass, path traversal, replayed webhooks, race conditions, dependency risk, exposed logs, bot abuse, expensive endpoint abuse.

Every security finding needs: severity, affected asset, scenario, fix, test, and monitoring signal.

## v1.4 Security Gate

For security-sensitive work, route to `references/32-security-gate-model.md` and `references/38-security-hardening-guide.md`. Produce controls, tests, monitoring, and no-deploy blockers. Do not provide offensive exploitation instructions. Verify AI-suggested dependencies before installation.
