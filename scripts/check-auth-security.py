#!/usr/bin/env python3
from __future__ import annotations
import re, sys
from pathlib import Path
PATTERNS={
 'HIGH JWT verification disabled':r'verify\s*:\s*false|jwt\.decode\s*\(',
 'HIGH insecure cookie flag':r'httpOnly\s*:\s*false|secure\s*:\s*false',
 'MEDIUM user enumeration wording':r'User not found|Email not registered|Password incorrect',
 'MEDIUM missing TODO MFA':r'TODO.*(?:mfa|2fa)|FIXME.*(?:mfa|2fa)',
 'MEDIUM possible plain password compare':r'password\s*(?:==|===)',
}
EXT={'.js','.jsx','.ts','.tsx','.py','.go','.java','.rb','.php','.cs'}; EXC={'.git','node_modules','dist','build','.next','.nuxt','coverage','vendor','__pycache__'}
def main():
    base=Path(sys.argv[1] if len(sys.argv)>1 else '.')
    findings=[]
    for f in base.rglob('*'):
        if f.parent.name=='scripts' and f.name.startswith('check-'): continue
        if not f.is_file() or f.suffix.lower() not in EXT or any(x in f.parts for x in EXC): continue
        lines=f.read_text(errors='ignore').splitlines()
        for i,line in enumerate(lines,1):
            for name,pat in PATTERNS.items():
                if re.search(pat,line,re.I): findings.append((name,f,i,line.strip()[:160]))
    if findings:
        code=0; print(f'AUTH SECURITY SCAN: {len(findings)} findings')
        for name,f,i,s in findings:
            print(f'[{name}] {f}:{i} :: {s}')
            if name.startswith('HIGH'): code=1
        return code
    print('Auth security scan passed.')
    return 0
if __name__=='__main__': raise SystemExit(main())
