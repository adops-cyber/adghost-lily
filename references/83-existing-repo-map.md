# Existing Repo Map System

<tldr>Purpose: make Lily understand an existing repo before it edits anything.</tldr>

Purpose: make Lily understand an existing repo before it edits anything.

## First rule

For existing repos, always run:

```txt
map → audit → gap report → plan → approve → fix
```

Never jump directly into large edits.

## Repo map sections

A repo map should include:

- project summary;
- detected stack;
- package managers;
- framework entry points;
- frontend structure;
- backend structure;
- API routes;
- database/migration files;
- auth/security files;
- tests;
- scripts;
- CI/CD;
- environment files;
- hot files;
- risky files;
- missing docs;
- current Lily stage.

## Hot files

Hot files are frequently changed or central files. Examples:
- app/router entry;
- auth middleware;
- schema/migrations;
- API route registry;
- main layout/theme;
- deployment config.

## Risky files

Risky files require approval before editing:
- migrations;
- auth/session/JWT/cookie logic;
- payment/billing logic;
- deployment/CI/CD;
- environment examples;
- security middleware;
- shared data models.

## Existing repo audit output

Use the Lily Result Structure (full-audit variant for read-only repo audits):

```md
Status line
Score, Verdict, Found (grouped by severity)
What I looked at
Sure / Guessing / Don't know
Proof it works
Fix first
Don't touch
Repo Summary · Detected Stack · Current Stage · Repo Map · Missing Docs · Structural Issues · Security/Test Risks · Priority Cleanup Plan · Files Lily Should Create First
```

## Reverse-engineering docs

If PRD/TRD/API/DB docs are missing, draft them from code but label assumptions. Do not invent business goals.
