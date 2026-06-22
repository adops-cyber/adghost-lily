# 11 — Auth, RBAC, and Security Checklist

<tldr>Prevent the common mistake: login exists, but authorization is broken.</tldr>

## Goal

Prevent the common mistake: login exists, but authorization is broken.

## Auth Checks

- Signup/login flow
- Password reset
- Email verification if needed
- Session handling
- JWT validation
- Refresh token handling
- Logout/session revocation
- Account suspension
- Account deletion
- MFA for admins if needed

## Authorization Checks

- User roles
- Permissions matrix
- Resource ownership checks
- Admin-only APIs
- Partner/client scoping
- Server-side enforcement
- UI hiding is not security

## Security Baseline

- Secrets in environment variables or secret manager
- No secrets in Git/frontend
- Backend input validation
- Output encoding
- Strict CORS
- CSRF protection where relevant
- Rate limiting
- Secure cookies where relevant
- Dependency scanning
- Audit logs
- Backups
- Error handling
- Security headers

## Prompt

```md
Design the auth, RBAC, and security model.
Include roles, permissions, protected routes, protected APIs, ownership checks, session/JWT rules, password reset, admin security, rate limits, CORS, CSRF, secrets handling, audit logs, and abuse cases.
```
