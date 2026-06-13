#!/usr/bin/env python3
from __future__ import annotations
import re, sys
from pathlib import Path
PATTERNS={
 'AWS access key':r"\bAKIA[0-9A-Z]{16}\b",
 'GitHub token':r"\bgh[pousr]_[A-Za-z0-9_]{30,}\b",
 'OpenAI key':r"\bsk-[A-Za-z0-9]{32,}\b",
 'Anthropic key':r"\bsk-ant-[A-Za-z0-9_-]{32,}\b",
 'Stripe live secret':r"\bsk_live_[A-Za-z0-9]{20,}\b",
 'Slack token':r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b",
 'Private key':r"-----BEGIN (?:RSA |DSA |EC |OPENSSH )?PRIVATE KEY-----",
 'Database URL':r"\b(?:postgres|postgresql|mysql|mongodb)://[^\s'\"]+",
 'JWT-like token':r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b",
 'Generic secret assignment':r"(?i)\b(secret|api[_-]?key|access[_-]?token|private[_-]?key|password)\s*[:=]\s*['\"][^'\"]{16,}['\"]",
}
EXCLUDES={'.git','node_modules','dist','build','.next','.nuxt','coverage','vendor','__pycache__'}
BINARY={'.png','.jpg','.jpeg','.webp','.gif','.pdf','.zip','.gz','.tar','.woff','.woff2','.ico'}
ALLOW=('example','placeholder','dummy','fake','changeme','your_','replace_me')
def skip(p):
    return any(x in p.parts for x in EXCLUDES) or p.suffix.lower() in BINARY or p.stat().st_size>2_000_000
def main():
    base=Path(sys.argv[1] if len(sys.argv)>1 else '.')
    findings=[]
    for f in (base.rglob('*') if base.is_dir() else [base]):
        if not f.is_file() or skip(f): continue
        try: lines=f.read_text(errors='ignore').splitlines()
        except Exception: continue
        for i,line in enumerate(lines,1):
            low=line.lower()
            for name,pat in PATTERNS.items():
                if re.search(pat,line) and not any(a in low for a in ALLOW): findings.append((name,f,i,line.strip()[:160]))
    if findings:
        print(f'SECRET SCAN FAILED: {len(findings)} potential secrets')
        for name,f,i,ctx in findings: print(f'[{name}] {f}:{i} :: {ctx}')
        return 1
    print('Secret scan passed.')
    return 0
if __name__=='__main__': raise SystemExit(main())
