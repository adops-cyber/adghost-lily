# Security Checklist

Project: `[name]`  
Date: `[date]`  
Reviewer: `[name]`

## Auth and Authorization

- [ ] Roles defined
- [ ] Permission matrix complete
- [ ] Protected routes mapped
- [ ] Protected APIs mapped
- [ ] Object ownership checks implemented
- [ ] Suspended/deleted user handling tested

## Secrets

- [ ] No secrets in Git
- [ ] `.env` ignored
- [ ] `.env.example` contains placeholders only
- [ ] Secret rotation documented
- [ ] Logs do not expose secrets

## API

- [ ] Input schemas exist
- [ ] Output schemas/DTOs exist
- [ ] Rate limits configured
- [ ] Request size limits configured
- [ ] CORS configured safely
- [ ] Errors sanitized

## Dependencies

- [ ] Lock file committed
- [ ] Dependency audit run
- [ ] New packages reviewed
- [ ] Known-bad versions blocked
- [ ] Install scripts reviewed for new packages

## Deployment Decision

- [ ] No Critical findings
- [ ] No High findings
- [ ] Rollback plan exists
- [ ] Backup/restore validated
- [ ] Monitoring enabled
