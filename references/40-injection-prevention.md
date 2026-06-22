# Injection Prevention

<tldr>- [ ] schema validation at API boundary</tldr>

## Checklist

- [ ] schema validation at API boundary
- [ ] parameterized queries
- [ ] no untrusted shell execution
- [ ] context-aware output encoding
- [ ] safe rich text sanitization
- [ ] validation for filters/sorts/redirects/paths
- [ ] negative tests for invalid and oversized input

## Agent Rule

When this domain is touched, load `references/32-security-gate-model.md` and `references/38-security-hardening-guide.md`, then produce controls, implementation steps, tests, and no-deploy blockers. Do not provide offensive exploitation instructions.
