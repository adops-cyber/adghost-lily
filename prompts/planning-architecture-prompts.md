# Planning Architecture Prompt Library

## Start Project
```md
I want to build [project]. Start at Stage 1. First challenge the idea, define the problem, target users, success metrics, and MVP boundary. Do not write code.
```

## PRD
```md
Create a strict PRD using `references/52-prd-template.md`. Remove weak scope. Make success measurable.
```

## TRD
```md
Create a TRD using `references/53-trd-template.md`. Include ADRs, security, observability, deployment, recovery, and overengineering warnings.
```

## Flows
```md
Create user, screen, API/system, error, state-machine, and notification flows using `references/54-user-flow-guide.md`.
```

## API + DB
```md
Design API and database together. Use `references/56-database-schema-guide.md` and `references/57-api-design-guide.md`. Verify every API operation has DB support and every endpoint has auth/role/ownership rules.
```
