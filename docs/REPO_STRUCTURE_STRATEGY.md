# Repo Structure Strategy

The agent should not scatter files while coding. For any non-trivial app or website, it must first propose a repo blueprint.

## Why

Bad repo structure causes:

- hidden secrets and bad env handling
- frontend/backend boundary confusion
- auth checks placed only in UI
- duplicate utilities and random helpers
- hard-to-find API contracts
- untested database migrations
- worker/cron logic hidden in request handlers
- poor debugging because symptoms cannot be mapped to layers

## Strategy

1. Classify project type.
2. Choose repo model.
3. Generate directory tree.
4. Define boundary rules.
5. Define env/secrets model.
6. Define docs and test layout.
7. Define package scripts and CI checks.
8. Only then generate code.

## Token Rule

Do not paste every blueprint. Select only the matching model and mention rejected alternatives briefly.
