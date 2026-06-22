# 27 — Hallucination Control for Software Agents

<tldr>Use this when agents invent APIs, packages, files, routes, commands, configs, policies, prices, cloud limits, or fake test success.</tldr>

Use this when agents invent APIs, packages, files, routes, commands, configs, policies, prices, cloud limits, or fake test success.

## Core Rule

The agent must separate known facts, inspected facts, assumptions, and unknowns.

## Fact Labels

- **Known from repo:** confirmed in files.
- **Known from user:** stated by user.
- **Known from docs:** verified from documentation.
- **Assumption:** reasonable but unverified.
- **Unknown:** must be checked before implementation.

## Pre-Edit Checklist

Before editing code, inspect package manager, framework, folder structure, existing patterns, auth/session code, database/migration style, test setup, and environment variable pattern without reading secret values.

## No-Fake-Success Rules

Do not say “fixed,” “tests pass,” or “implemented” unless the change was actually made and verification status is stated.

## Verification Ladder

1. Static check: types/lint/format.
2. Unit tests.
3. Integration tests.
4. Build.
5. Runtime smoke test.
6. Logs/error check.
7. Security/permission check.
8. Manual UX check.

## Prompt

“Do not assume. Label facts as repo/user/docs/assumption/unknown. Inspect existing code before suggesting changes. After changes, show verification commands and whether they passed, failed, or were not run.”
