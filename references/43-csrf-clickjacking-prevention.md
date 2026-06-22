# CSRF and Clickjacking Prevention

<tldr>- [ ] GET does not mutate state</tldr>

## Checklist

- [ ] GET does not mutate state
- [ ] CSRF tokens for cookie-auth state changes
- [ ] SameSite cookies
- [ ] Origin/Referer validation where appropriate
- [ ] frame-ancestors or X-Frame-Options
- [ ] step-up confirmation for sensitive actions

## Agent Rule

When this domain is touched, load `references/32-security-gate-model.md` and `references/38-security-hardening-guide.md`, then produce controls, implementation steps, tests, and no-deploy blockers. Do not provide offensive exploitation instructions.
