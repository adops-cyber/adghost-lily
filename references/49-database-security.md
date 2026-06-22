# Database Security

<tldr>- [ ] DB not public</tldr>

## Checklist

- [ ] DB not public
- [ ] least-privilege app user
- [ ] separate admin/maintenance credentials
- [ ] versioned migrations
- [ ] tenant ownership constraints
- [ ] indexes for auth filters
- [ ] encrypted backups if needed
- [ ] restore test
- [ ] audit logs
- [ ] RLS where suitable

## Agent Rule

When this domain is touched, load `references/32-security-gate-model.md` and `references/38-security-hardening-guide.md`, then produce controls, implementation steps, tests, and no-deploy blockers. Do not provide offensive exploitation instructions.
