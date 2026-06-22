# File Upload Security

<tldr>- [ ] allowed extensions and MIME types defined</tldr>

## Checklist

- [ ] allowed extensions and MIME types defined
- [ ] server-side size limits
- [ ] server-generated filenames
- [ ] storage outside executable webroot
- [ ] private/public access separated
- [ ] download authorization
- [ ] SVG/HTML policy
- [ ] upload rejection logs

## Agent Rule

When this domain is touched, load `references/32-security-gate-model.md` and `references/38-security-hardening-guide.md`, then produce controls, implementation steps, tests, and no-deploy blockers. Do not provide offensive exploitation instructions.
