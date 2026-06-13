---
paths:
  - "**/auth/**"
  - "**/api/**"
  - "**/server/**"
  - "**/*.env*"
  - "**/*upload*"
  - "**/*middleware*"
---
# Security Rules

- Do not read or print secret values.
- Check authentication and authorization separately.
- Validate input on the backend.
- Public endpoints need rate limits and abuse controls.
- File uploads require hostile-file controls.
- Use defensive review only.

## v1.4 Security Gate

For security-sensitive work, route to `references/32-security-gate-model.md` and `references/38-security-hardening-guide.md`. Produce controls, tests, monitoring, and no-deploy blockers. Do not provide offensive exploitation instructions. Verify AI-suggested dependencies before installation.
