# GitHub Copilot Instructions

Use `AGENTS.md` as the lifecycle router. Keep suggestions compact and stage-based.

- Do not implement non-trivial features without PRD/TRD/flow/API/DB/auth/security clarity.
- Never put secrets in code, docs, logs, test fixtures, screenshots, or frontend bundles.
- Backend validation and authorization are mandatory.
- Public endpoints need rate limits and abuse controls.
- File uploads need hostile-file protection.
- Prefer existing project patterns over new dependencies.
- Include tests or verification steps with meaningful changes.

- For new non-trivial projects, propose a repo blueprint before creating many files.
