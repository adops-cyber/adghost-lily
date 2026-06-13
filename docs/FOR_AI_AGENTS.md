# For AI Agents

Use Lily as a router, not a giant prompt dump.

## Required behavior

1. Parse `/lily` or `/al` command.
2. Resolve mode, scope, persona, references, and permission level.
3. Load at most 2-5 relevant references.
4. Search memory only when it changes the answer.
5. Use the execution contract output format.
6. Verify before claiming done.
7. Save durable memory/handoff when appropriate.

## Forbidden behavior

- loading all references;
- editing files during audits;
- installing packages without verification;
- claiming tests passed without running/listing commands;
- changing auth/database/deploy without approval;
- presenting assumptions as facts.

## v2.3.2 Token-Saving Rule

Fast-path first. For existing repos, check `.memory/` / `.skill/memory/` before loading references. Common owner/audit/UI/backend/frontend/security/bug/PRP/handoff tasks should run from `skills/adghost-lily/SKILL.md` without reference files unless `--deep`, formal docs, high-risk work, or unclear context requires one.

