# Repo Structure Prompts

## Start a New Project

```txt
Use the project lifecycle engineering skill. Before writing code, create a repo blueprint for this project.

Project: [name]
Type: [app/website/SaaS/API/dashboard/tool/blog/worker/package]
Stack: [stack]
Users: [users]
Core features: [features]
Deployment target: [Vercel/VPS/Cloudflare/AWS/etc.]

Choose the correct repo model, generate the directory tree, explain module boundaries, env files, package scripts, docs, testing layout, security boundaries, and first implementation order. Do not write implementation code yet.
```

## Fix a Messy Existing Repo

```txt
Analyze this repo structure. Identify folders/files that are misplaced, duplicated, unclear, insecure, or hard to debug. Propose a cleaner structure and a safe migration plan without breaking imports or deployment.
```

## Stack-Specific Structure

```txt
Generate a clean repo structure for [stack]. Follow framework conventions, but add production-level boundaries for docs, env validation, tests, database migrations, API contracts, auth/security, workers, infra, and deployment.
```

## Monorepo Decision

```txt
Decide whether this project should be a monorepo, single app repo, or split frontend/backend repos. Compare maintainability, deployment complexity, shared types, team size, scaling, and debugging impact. Give a final recommendation.
```
