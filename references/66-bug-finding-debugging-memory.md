# Bug Finding with Docs and Memory

<tldr>Find bugs faster without hallucinating fixes.</tldr>

## Goal

Find bugs faster without hallucinating fixes.

## Protocol

1. Classify the layer: frontend, backend, API, database, auth, upload/storage, deployment, security, SEO, or agent/tooling.
2. Search memory for similar bugs only if the issue may be recurring.
3. Read the smallest relevant reference:
   - frontend: `references/07-frontend.md`
   - backend: `references/08-backend.md`
   - API: `references/09-api-design.md` and `references/57-api-design-guide.md`
   - database: `references/10-database.md` and `references/56-database-schema-guide.md`
   - auth/security: `references/11-auth-security.md`, `references/32-security-gate-model.md`
   - tests/launch: `references/14-testing-launch.md`
   - general debugging: `references/17-debugging-playbooks.md`, `references/28-agent-debugging-protocol.md`
4. Identify the first real error from logs/stack trace/build output.
5. Form one hypothesis at a time.
6. Make the smallest safe change.
7. Run the smallest useful verification command.
8. Save durable root cause and fix to bug memory.

## Required Bug Report Format

```md
## Symptom
## First Real Error
## Affected Layer
## Evidence
## Docs / Memory Checked
## Root Cause
## Fix
## Verification
## Regression Test
## Memory Update
```

## Rules

- Do not rewrite the whole system for a local bug.
- Do not add dependencies before checking existing stack.
- Do not claim the bug is fixed without a verification command/output.
- If the docs contradict the code, mark docs stale and update the relevant artifact.
