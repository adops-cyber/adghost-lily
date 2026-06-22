# Cryptographic Failures

<tldr>- [ ] no custom crypto</tldr>

## Checklist

- [ ] no custom crypto
- [ ] modern password hashing
- [ ] secure random tokens
- [ ] TLS in production
- [ ] secret manager or env variables
- [ ] no secret logging
- [ ] key rotation procedure
- [ ] encrypted backups where needed

## Agent Rule

When this domain is touched, load `references/32-security-gate-model.md` and `references/38-security-hardening-guide.md`, then produce controls, implementation steps, tests, and no-deploy blockers. Do not provide offensive exploitation instructions.
