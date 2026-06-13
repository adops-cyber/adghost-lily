# Lily Command Router

When the user writes `/lily`, `/al`, Lily, or AL, route through AdGhost Lily.

Low-token rules:
- Fast-path first from `skills/adghost-lily/SKILL.md`.
- Existing repos: check `.memory/` / `.skill/memory/` before any reference file.
- Common audits/bugs/PRPs/handoffs should use zero-reference fast paths.
- Load `references/80-lily-command-router.md` only for `--deep` or unclear command routing.
- Load max 1 domain reference unless cross-domain work truly needs 2.
- Audit commands are read-only.
- Auth/database/deploy/package changes require approval.
- Verify before saying done.
