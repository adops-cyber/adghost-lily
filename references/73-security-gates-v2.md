<!-- Imported and integrated from uploaded v2.0 file: SECURITY_GATES.md. Use as scoped reference, not always-loaded context. -->

# 🛡️ Security Gates System v2.0

<tldr>Security is not an afterthought.</tldr>

## Security-First Principle

**Security is not an afterthought. It is a continuous gate.**

Every stage has security requirements. No deployment without security sign-off.

## The 10 Security Gates

### Gate 1: Secret Management Gate
**When:** Before any code is written.
**Check:**
```bash
# Ensure .env.example exists and is committed
[ -f .env.example ] || echo "FAIL: .env.example missing"

# Ensure .env.local is gitignored
grep -q "\.env\.local" .gitignore || echo "FAIL: .env.local not gitignored"

# Ensure no secrets in code
./scripts/check-secrets-patterns.py
```

**Requirements:**
- ✅ `.env.example` with all required variables (no real values)
- ✅ `.env.local` in `.gitignore`
- ✅ No hardcoded secrets in source code
- ✅ Secrets loaded via environment variables only
- ✅ Secret rotation policy documented

---

### Gate 2: Authentication Gate
**When:** Before implementing auth.
**Check:**
```bash
./scripts/check-auth-security.py
```

**Requirements:**
- ✅ Password hashing with bcrypt/argon2 (never MD5/SHA1)
- ✅ JWT with secure secret + expiration
- ✅ Rate limiting on login endpoints (5 attempts / 15 min)
- ✅ Account lockout after failed attempts
- ✅ 2FA support for admin accounts
- ✅ Session invalidation on logout
- ✅ Secure cookie settings (HttpOnly, Secure, SameSite)

---

### Gate 3: Authorization Gate
**When:** Before implementing protected routes.
**Check:**
```bash
# Verify RBAC is implemented
grep -r "role\|permission\|authorize" src/ --include="*.ts"
```

**Requirements:**
- ✅ RBAC (Role-Based Access Control) defined
- ✅ Principle of least privilege
- ✅ Resource-level permissions (not just route-level)
- ✅ Admin endpoints require admin role
- ✅ API endpoints verify ownership
- ✅ No client-side auth checks (server-side only)

---

### Gate 4: Input Validation Gate
**When:** Before accepting any user input.
**Check:**
```bash
python3 scripts/check-advanced-threats.py
python3 scripts/check-security.py
```

**Requirements:**
- ✅ All inputs validated (type, length, format)
- ✅ SQL parameterized queries (never string concatenation)
- ✅ NoSQL injection prevention
- ✅ XSS prevention (output encoding)
- ✅ File upload validation (type, size, content scan)
- ✅ CSRF tokens on state-changing requests

---

### Gate 5: API Security Gate
**When:** Before API deployment.
**Check:**
```bash
python3 scripts/security-gate.py --dir . --strict
```

**Requirements:**
- ✅ Rate limiting on all endpoints
- ✅ CORS properly configured (whitelist, not wildcard)
- ✅ API versioning in URL (/v1/, /v2/)
- ✅ Request size limits (10MB max)
- ✅ Timeout configuration (30s max)
- ✅ Error messages don't leak internals
- ✅ HTTPS only (HSTS header)

---

### Gate 6: Database Security Gate
**When:** Before database setup.
**Check:**
```bash
python3 scripts/check-security.py
```

**Requirements:**
- ✅ Connection string uses SSL/TLS
- ✅ Database user has minimal permissions
- ✅ Sensitive data encrypted at rest
- ✅ PII fields encrypted
- ✅ Audit logging enabled
- ✅ Backup encryption
- ✅ Connection pooling with max limits

---

### Gate 7: Dependency Security Gate
**When:** Before installing dependencies.
**Check:**
```bash
npm audit --audit-level=moderate
./scripts/check-dependencies-security.py
```

**Requirements:**
- ✅ Zero critical/high vulnerabilities
- ✅ Dependencies pinned (no ^ or ~)
- ✅ No deprecated packages
- ✅ License compliance check
- ✅ Supply chain verification (checksums)
- ✅ No packages with < 100 weekly downloads

---

### Gate 8: File Upload Security Gate
**When:** Before implementing file uploads.
**Check:**
```bash
./scripts/check-file-upload-security.py
```

**Requirements:**
- ✅ File type whitelist (not blacklist)
- ✅ File size limits
- ✅ Content-type verification (magic numbers)
- ✅ Virus scanning (ClamAV)
- ✅ Storage outside web root
- ✅ Filename sanitization
- ✅ No execution permissions on uploaded files

---

### Gate 9: SSRF Prevention Gate
**When:** Before making outbound requests.
**Check:**
```bash
./scripts/check-ssrf-risk.py
```

**Requirements:**
- ✅ URL whitelist for outbound requests
- ✅ Internal IP blocklist (169.254, 10., 192.168., 127.)
- ✅ DNS rebinding protection
- ✅ Request timeout limits
- ✅ No user-controlled URLs in server-side requests

---

### Gate 10: Monitoring & Incident Response Gate
**When:** Before production deployment.
**Check:**
```bash
# Verify monitoring is configured
[ -f monitoring/docker-compose.yml ] || echo "FAIL: Monitoring not configured"
```

**Requirements:**
- ✅ Security event logging
- ✅ Failed login attempt monitoring
- ✅ Unusual traffic pattern alerts
- ✅ Error rate monitoring
- ✅ Incident response playbook
- ✅ On-call rotation defined
- ✅ Automated security scanning in CI

## Security Gate Enforcement

```
Development
    ↓
Gate 1: Secrets → Fail? → Fix → Re-run
    ↓
Gate 2: Auth → Fail? → Fix → Re-run
    ↓
Gate 3: Authorization → Fail? → Fix → Re-run
    ↓
Gate 4: Input Validation → Fail? → Fix → Re-run
    ↓
Gate 5: API Security → Fail? → Fix → Re-run
    ↓
Gate 6: Database Security → Fail? → Fix → Re-run
    ↓
Gate 7: Dependencies → Fail? → Fix → Re-run
    ↓
Gate 8: File Upload → Fail? → Fix → Re-run
    ↓
Gate 9: SSRF → Fail? → Fix → Re-run
    ↓
Gate 10: Monitoring → Fail? → Fix → Re-run
    ↓
ALL SECURITY GATES PASSED → Deploy Allowed
```

## Security Gate Blockers

**These are ABSOLUTE BLOCKERS. No exceptions.**

```
❌ Hardcoded secrets in code
❌ SQL injection vulnerabilities
❌ XSS vulnerabilities
❌ Missing authentication on protected routes
❌ Critical/high dependency vulnerabilities
❌ No HTTPS
❌ No input validation
❌ No rate limiting on auth endpoints
```

## Security Scan Scripts

All security scripts are in `./scripts/`:

```bash
scripts/
├── check-secrets-patterns.py      # Detect hardcoded secrets
├── check-auth-security.py         # Auth implementation audit
├── check-advanced-threats.py      # SSTI/ReDoS/NoSQL/clipboard/replay/LPDoS/env-leak
├── check-security.py              # SQL/NoSQL/XSS and code-pattern checks
├── security-gate.py               # All scanners + owner verdict (use this first)
├── check-dependencies-security.py # Dependency vulnerability scan
├── check-file-upload-security.py  # File upload security
├── check-ssrf-risk.py             # SSRF vulnerability scan
├── pre-commit-security-hook.sh    # Pre-commit security gate
└── secure-edit-check.py           # Write-time per-file enforcement
```

## AI Agent Security Behavior

When AI writes code, it MUST:

```
1. NEVER hardcode secrets
2. ALWAYS validate user input
3. ALWAYS use parameterized queries
4. ALWAYS implement rate limiting
5. ALWAYS check authorization
6. ALWAYS sanitize output
7. NEVER trust client-side data
8. ALWAYS use HTTPS
9. ALWAYS log security events
10. NEVER skip security gates
```
