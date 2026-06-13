# Threat Model Template

## Assets

- user/admin accounts
- tenant/customer data
- API keys/secrets
- uploaded files
- logs/backups
- CI/CD credentials

## Actors

- anonymous visitor
- authenticated user
- tenant member
- admin/super admin
- external integration
- worker/internal service
- malicious bot
- compromised dependency
- overprivileged AI agent

## Trust Boundaries

- browser to API
- public API to private service
- app to database
- app to object storage
- app to external APIs
- CI/CD to production
- AI agent to repository/filesystem/shell

## Risk Record

For each risk document: risk, affected asset, likelihood, impact, control, test, monitoring signal, owner.
