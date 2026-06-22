# Secure Coding Rules (write-time) — AI must apply while generating code

<tldr>Defensive only. These are the rules the AI follows as it writes code so the output is secure by default, not patched afterward.</tldr>

Defensive only. These are the rules the AI follows **as it writes code** so the output is secure by default, not patched afterward. The scanners (`scripts/security-gate.py`) are the safety net; this file is the prevention.

How to use: pick the rows that touch what you're writing, apply the DO, avoid the DON'T. Anything you can't verify (a package behavior, an API) → mark `Unknown`, don't guess. After writing security-sensitive code, run `/lily secure`.

---

## The 12 always-on rules

1. **Validate all input at the boundary.** Type, length, range, format, allow-list. Reject unknown fields. Server-side validation is authority; client-side is only UX.
2. **Parameterize every query.** Never build SQL/NoSQL/LDAP/OS commands by string concatenation with input.
3. **Encode output by context.** HTML, attribute, JS, URL, CSS each need their own escaping. Never inject raw input into HTML/templates.
4. **AuthN ≠ AuthZ.** On every protected action check: logged in + role + **object ownership / tenant**. Default deny.
5. **Keep secrets server-side.** No secrets in code, frontend bundles, `NEXT_PUBLIC_*`/`VITE_*`/`REACT_APP_*`, logs, errors, or client storage. Load from env; commit only `.env.example`.
6. **Least privilege everywhere.** DB users, tokens, API scopes, file permissions, CORS origins — grant the minimum.
7. **Cap and time-bound work.** Request body size limits, pagination caps, query/regex timeouts, password length cap before hashing. Prevent resource-exhaustion DoS.
8. **Fail safe and quiet.** Generic error messages to clients; full detail only in server logs (with secrets redacted). No stack traces to users.
9. **Use vetted libraries, not hand-rolled crypto/auth.** Strong hashing for passwords (bcrypt/argon2), CSPRNG for tokens, current TLS. No MD5/SHA1 for security, no `Math.random()` for secrets.
10. **Make state-changing requests un-replayable.** CSRF tokens or same-site cookies; verify webhook signatures + timestamp + dedupe by id; idempotency keys on payments.
11. **Treat uploads and outbound URLs as hostile.** Validate type/content/size, rename, store outside webroot, no execution. Block SSRF: allow-list outbound hosts, no fetching user-supplied internal URLs.
12. **Pin and check dependencies.** Lockfile committed, no unvetted/typosquatted packages, audit before adding. Verify a package exists before importing it.

---

## Threat → rule → DO / DON'T (matches the scanners)

| Threat | While writing code | DON'T | DO |
|---|---|---|---|
| **SQL injection** | Data access | `db.query("... WHERE id=" + id)` | Parameterized: `db.query("... WHERE id=$1", [id])` / ORM bindings |
| **NoSQL injection** | Mongo/doc queries | `Model.find(req.query)` ; `$where: userInput` | Build query from validated fields; cast types; reject object-valued params |
| **SSTI** | Server templates | `render_template_string(userInput)` ; `Template(a+b)` | Render static templates with escaped context; never compile runtime strings; sandbox if unavoidable |
| **XSS** | Rendering HTML | `el.innerHTML = input` ; `dangerouslySetInnerHTML` raw | Text nodes / framework escaping; sanitize rich text with a vetted lib (DOMPurify) |
| **Command injection** | Shell/OS calls | `exec("cmd " + input)` ; `shell=True` with input | Pass args as an array; avoid shells; allow-list commands |
| **ReDoS** | Regex on input | nested quantifiers `(a+)+`, `(.*)*` on user data | Linear/anchored regex; input length cap; engine timeout |
| **LPDoS / resource DoS** | Hashing, parsing, loops | `bcrypt.hash(pw)` with no length cap; body parser w/o limit | Cap password ≤72 bytes; `json({limit:'100kb'})`; pagination + query timeouts |
| **Env leak** | Config & logging | `NEXT_PUBLIC_API_SECRET`; `console.log(process.env)`; commit `.env` | Secrets server-side only; redact logs; `.env` gitignored, `.env.example` committed |
| **Clipboard attack** | Browser clipboard | auto `navigator.clipboard.writeText(secret)` / silent read | Clipboard only on explicit user action; never auto-copy sensitive data |
| **Replay attack** | Webhooks, payments, state changes | trust webhook body; no nonce/idempotency | Verify signature + timestamp window + dedupe by event id; idempotency keys; CSRF/same-site |
| **SSRF** | Outbound fetch | `fetch(req.body.url)` to arbitrary host | Allow-list hosts/schemes; resolve+block private IPs; no redirects to internal |
| **Broken authz (IDOR)** | Any owned resource | `getDoc(req.params.id)` with no owner check | `where id = :id AND owner = :user`; default deny; 404 on cross-tenant |
| **Weak crypto** | Tokens, hashing | `md5()`, `sha1()`, `Math.random()` for secrets | bcrypt/argon2 for passwords; `crypto.randomBytes`/`secrets` for tokens |
| **Insecure cookies/JWT** | Sessions | `httpOnly:false`, `secure:false`, `jwt.verify(..., {verify:false})` | `httpOnly+secure+sameSite`; always verify signature + `exp` + `aud`/`iss` |
| **Dependency risk** | Adding a package | install unpinned/unknown package | verify it exists, pin in lockfile, prefer maintained libs; `scripts/verify-package.sh` |

---

## Per-language quick notes

- **JS/TS:** parameterized queries via the driver/ORM; `express.json({limit})`; `helmet` for headers; never `eval`/`Function(str)`; validate with zod/joi; `dangerouslySetInnerHTML` only with DOMPurify.
- **Python:** parameterized DB API (`cur.execute(sql, params)`); never `subprocess(..., shell=True)` with input; never `eval/exec` on input; Jinja autoescape on, no `render_template_string` on input; pydantic for validation.
- **Any backend route:** validate → authorize (role + ownership) → act → encode output → log (redacted). That order, every time.

---

## Verification (don't claim "secure" without it)

```txt
python scripts/security-gate.py --dir <app-source>      # all 7 scanners, owner verdict
python scripts/security-gate.py --dir <src> --strict    # CI/pre-commit: exit 1 on findings
```

Security-sensitive code (auth, sessions, uploads, payments, public endpoints, secrets, DB access, external calls) is not "done" until the gate passes or every finding is reviewed and justified. Output defenses, mitigations, and tests only — never exploit instructions.
