---
description: Backend/API rules for Node, Nest, Express, Hono, Fastify, Python, FastAPI, Django, Flask, PHP, Laravel, Go, Java, webhooks, workers, cron, and integrations.
globs: "**/*.{ts,js,py,php,go,rs,java,cs}"
alwaysApply: false
---

# Backend and API Rules

Backend owns sensitive logic. Every endpoint needs: input validation, auth requirement decision, authorization/ownership check, rate-limit/abuse rule, error shape, logs, tests.

For public APIs: limit cost, validate aggressively, rate-limit, monitor, avoid data leakage.

For webhooks: verify signature, timestamp, idempotency key, replay window, retry behavior, dead-letter path, audit log.

For workers/cron: define trigger, schedule, retry, idempotency, locking, backoff, observability, and failure recovery.
