# Security Gate Model

<tldr>Security is not a final checklist.</tldr>

Security is not a final checklist. It is a gate at every software stage.

## Required Gates

1. **Planning gate** — identify sensitive data, actors, roles, trust boundaries, and abuse cases.
2. **Architecture gate** — define auth, authorization, secrets, storage, network, logging, backup, and deployment boundaries.
3. **Repo blueprint gate** — include `security/`, templates, CI checks, pre-commit hooks, and incident playbooks before coding.
4. **Implementation gate** — validate input, enforce ownership checks, rate-limit abuse paths, and keep secrets server-side.
5. **Pre-launch gate** — no deploy with unresolved Critical/High findings.
6. **Maintenance gate** — rerun scans after dependency, auth, upload, API, DB, CI/CD, or deployment changes.

## No-Deploy Conditions

Do not recommend production deployment if:

- secrets are detected in source
- authentication or authorization is incomplete
- file upload stores executable or unvalidated user files
- user-controlled URL fetch lacks SSRF protection
- database/storage is publicly exposed
- dependency policy detects known-bad versions
- Critical/High issues remain unresolved

## Finding Format

Every security finding must include:

- severity
- evidence
- affected files/routes/components
- impact
- recommended fix
- verification test
- deployment decision
