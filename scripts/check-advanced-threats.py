#!/usr/bin/env python3
"""Advanced defensive threat scanner for AdGhost Lily.

Detects risk patterns the base scanners miss:
SSTI, ReDoS, NoSQL injection, LPDoS (resource/long-password DoS),
clipboard misuse, replay-protection gaps, and env-leak to the frontend / logs.

Defensive only: it flags risks and suggests fixes. It never exploits anything.
Heuristic line + file scan; mark findings, exit 1 on any HIGH (so the gate flags it).

Usage: python check-advanced-threats.py [DIR]   (default: .)
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

# Line-level patterns: name -> (regex, fix hint)
LINE_PATTERNS = {
    # --- SSTI ---
    "HIGH SSTI render_template_string": (
        r"render_template_string\s*\(",
        "Never render user input as a template; render a static template with escaped context.",
    ),
    "HIGH SSTI Jinja from_string": (
        r"\.from_string\s*\(",
        "Avoid compiling templates from runtime strings; use sandboxed/static templates.",
    ),
    "HIGH SSTI string-built template": (
        r"\b(?:Template|Environment)\s*\([^)]*(?:\+|f[\"'])",
        "Do not concatenate user input into a template source.",
    ),
    # --- NoSQL injection ---
    "HIGH NoSQL $where/operator": (
        r"\$where\s*[:=]|\$(?:ne|gt|gte|lt|lte|regex)\s*:\s*(?:req|request|body|params|query)\b",
        "Validate/cast types; reject object-valued query params; use parameterized queries.",
    ),
    "HIGH NoSQL user input in query": (
        r"\.(?:find|findOne|update\w*|delete\w*|remove|aggregate)\s*\(\s*(?:req|request|ctx|body|params|query)\b",
        "Build the query from validated fields, not the raw request object.",
    ),
    # --- ReDoS ---
    "MEDIUM ReDoS nested quantifier": (
        # Nested quantifier with NO whitespace inside the group, e.g. (a+)+ (.*)* (\w+)*
        # The no-whitespace rule avoids matching ordinary code like (a + b) + c.
        r"\([^)\s]{0,40}[+*]\)[+*]",
        "Avoid nested/overlapping quantifiers; use anchored, linear regex or a size cap + timeout.",
    ),
    # --- LPDoS / resource exhaustion ---
    "MEDIUM LPDoS unbounded password hash": (
        r"bcrypt\.(?:hash|hashpw|compare)\s*\(|scrypt\s*\(|pbkdf2",
        "Cap input length (e.g. <=72 bytes for bcrypt) before hashing to prevent long-password DoS.",
    ),
    "MEDIUM LPDoS body parser without limit": (
        r"express\.json\(\s*\)|bodyParser\.json\(\s*\)",
        "Set a body size limit, e.g. express.json({ limit: '100kb' }).",
    ),
    # --- clipboard ---
    "MEDIUM clipboard access": (
        r"navigator\.clipboard\.(?:readText|writeText|read|write)\s*\(|document\.execCommand\(\s*['\"]copy",
        "Review clipboard use; never auto-read/write sensitive data without explicit user action.",
    ),
    # --- env leak ---
    "HIGH env leak to frontend bundle": (
        r"(?:NEXT_PUBLIC_|VITE_|REACT_APP_|PUBLIC_|NUXT_PUBLIC_|EXPO_PUBLIC_)[A-Z0-9_]*(?:SECRET|KEY|TOKEN|PASSWORD|PRIVATE)",
        "Public-prefixed env vars ship to the client. Move secrets server-side.",
    ),
    "MEDIUM env leak via logs": (
        r"(?:console\.(?:log|error|warn|info)|print|logger\.\w+)\s*\([^)]*(?:process\.env|os\.environ)",
        "Do not log environment variables; redact before logging.",
    ),
}

# Files that look like request/webhook handlers but lack replay protection.
WEBHOOK_HINT = re.compile(r"webhook|/hooks?\b|stripe|paypal|razorpay|svix", re.I)
REPLAY_GUARD = re.compile(
    r"signature|x-signature|nonce|timestamp|idempoten|constructEvent|verifyHeader|hmac",
    re.I,
)

EXT = {".js", ".jsx", ".ts", ".tsx", ".py", ".go", ".java", ".rb", ".php", ".cs", ".mjs", ".cjs", ".vue", ".svelte"}
EXC = {".git", "node_modules", "dist", "build", ".next", ".nuxt", "coverage", "vendor", "__pycache__", ".memory"}


def iter_files(base: Path):
    # Single explicit file: scan it regardless of extension (the caller chose it).
    if base.is_file():
        yield base
        return
    for f in base.rglob("*"):
        if not f.is_file():
            continue
        if any(x in f.parts for x in EXC):
            continue
        # Skip Lily's own scanner files (they contain the patterns as strings).
        if f.parent.name == "scripts" and f.name.startswith("check-"):
            continue
        if f.suffix.lower() not in EXT:
            continue
        try:
            if f.stat().st_size > 2_000_000:
                continue
        except OSError:
            continue
        yield f


def main():
    base = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    findings = []  # (name, file, line, snippet, fix)

    # Committed real .env (not .env.example / .env.sample) = HIGH env leak.
    if base.is_dir():
        for envf in base.rglob(".env*"):
            if envf.is_file() and not re.search(r"\.(example|sample|template)$", envf.name):
                findings.append(("HIGH env leak committed .env", envf, 0,
                                 envf.name, "Remove from VCS and add to .gitignore; rotate any exposed secret."))

    for f in iter_files(base):
        try:
            text = f.read_text(errors="ignore")
        except Exception:
            continue
        lines = text.splitlines()
        for i, line in enumerate(lines, 1):
            s = line.strip()
            low = s.lower()
            if s.startswith(("//", "#", "*")) and ("example" in low or "test" in low):
                continue
            for name, (pat, fix) in LINE_PATTERNS.items():
                if re.search(pat, line, re.I):
                    findings.append((name, f, i, s[:160], fix))
        # File-level replay-protection gap.
        if WEBHOOK_HINT.search(text) and not REPLAY_GUARD.search(text):
            findings.append(("MEDIUM replay protection missing", f, 0,
                             "webhook/payment handler with no signature/nonce/timestamp/idempotency",
                             "Verify provider signature + reject stale timestamps + dedupe by event id."))

    if not findings:
        print("Advanced threat scan passed.")
        return 0

    code = 0
    print(f"ADVANCED THREAT SCAN: {len(findings)} finding(s)")
    for name, f, i, s, fix in findings:
        loc = f"{f}:{i}" if i else str(f)
        print(f"[{name}] {loc} :: {s}")
        print(f"    fix: {fix}")
        if name.startswith("HIGH"):
            code = 1
    return code


if __name__ == "__main__":
    raise SystemExit(main())
