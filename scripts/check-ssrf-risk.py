#!/usr/bin/env python3
from __future__ import annotations
import re, sys
from pathlib import Path
FETCH=[r'fetch\s*\(',r'axios\.(?:get|post|request)\s*\(',r'requests\.(?:get|post|request)\s*\(',r'urlopen\s*\(',r'http\.get\s*\(']
SAFE=[r'allowlist',r'validate_?url',r'block_private',r'isPrivateIP',r'private_ip',r'urlparse',r'new URL',r'DNS']
EXT={'.js','.jsx','.ts','.tsx','.py','.go','.java','.rb','.php','.cs'}; EXC={'.git','node_modules','dist','build','.next','.nuxt','coverage','vendor','__pycache__'}
def main():
    base=Path(sys.argv[1] if len(sys.argv)>1 else '.')
    findings=[]
    for f in base.rglob('*'):
        if f.parent.name=='scripts' and f.name.startswith('check-'): continue
        if not f.is_file() or f.suffix.lower() not in EXT or any(x in f.parts for x in EXC): continue
        text=f.read_text(errors='ignore'); has_safe=any(re.search(p,text,re.I) for p in SAFE)
        for i,line in enumerate(text.splitlines(),1):
            if any(re.search(p,line,re.I) for p in FETCH) and not has_safe:
                findings.append(('HIGH possible outbound fetch without visible URL validation',f,i,line.strip()[:160]))
    if findings:
        print(f'SSRF RISK SCAN: {len(findings)} findings')
        for name,f,i,s in findings: print(f'[{name}] {f}:{i} :: {s}')
        return 1
    print('SSRF risk scan passed.')
    return 0
if __name__=='__main__': raise SystemExit(main())
