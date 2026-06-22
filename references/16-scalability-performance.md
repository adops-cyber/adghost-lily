# 16 — Scalability, Performance, and Cost Checklist

<tldr>Do not scale imaginary traffic.</tldr>

## Reality Rule

Do not scale imaginary traffic. Measure first.

## Questions

- Which page or endpoint is slow?
- Which database query is slow?
- Which external API is unreliable?
- Which task should move to a worker?
- What can be cached?
- What can use CDN?
- Which endpoints need stricter rate limits?
- What is the cost driver?
- What is the rollback plan?

## Scaling Tools

- CDN
- Static rendering
- Edge caching
- API caching
- Database indexes
- Query optimization
- Read replicas when justified
- Queues
- Workers
- Background jobs
- Object storage
- Image optimization
- Rate limits
- Load testing
- Horizontal scaling
- Autoscaling
- Observability
- Cost budgets

## Prompt

```md
Analyze this project for scalability and performance.
Current traffic: [traffic]
Current bottlenecks: [issues]
Stack: [stack]

Identify frontend, backend, database, API, worker, storage, caching, CDN, rate limit, load testing, deployment, and cost bottlenecks.
Give a practical scaling plan in order.
```
