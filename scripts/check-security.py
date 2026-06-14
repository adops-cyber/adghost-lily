#!/usr/bin/env python3
from __future__ import annotations
import re, sys
from pathlib import Path
PATTERNS={
 'HIGH shell=True':r'subprocess\.(?:run|call|Popen)\([^\n]*shell\s*=\s*True',
 'HIGH dynamic code execution':r'\b(eval|exec)\s*\(',
 'HIGH string-built query':r'\b(query|execute|raw)\s*\([^\n]*(\+|`|f["\'])',
 'MEDIUM innerHTML':r'\.innerHTML\s*=',
 'MEDIUM document.write':r'document\.write\s*\(',
 'MEDIUM weak hash':r'\b(md5|sha1)\s*\(',
 'MEDIUM insecure random':r'Math\.random\s*\(',
 'HIGH wildcard CORS':r'Access-Control-Allow-Origin.*\*|origin\s*:\s*["\']\*["\']',
 'HIGH JWT verify disabled':r'verify\s*:\s*false|jwt\.decode\s*\(',
}
EXT={'.js','.jsx','.ts','.tsx','.py','.go','.java','.rb','.php','.cs','.mjs','.cjs'}; EXC={'.git','node_modules','dist','build','.next','.nuxt','coverage','vendor','__pycache__'}
def main():
    base=Path(sys.argv[1] if len(sys.argv)>1 else '.')
    findings=[]
    files=[base] if base.is_file() else base.rglob('*')
    for f in files:
        if base.is_dir():
            if f.parent.name=='scripts' and f.name.startswith('check-'): continue
            if not f.is_file() or f.suffix.lower() not in EXT or any(x in f.parts for x in EXC) or f.stat().st_size>2_000_000: continue
        elif not f.is_file(): continue
        try: lines=f.read_text(errors='ignore').splitlines()
        except Exception: continue
        for i,line in enumerate(lines,1):
            s=line.strip(); low=s.lower()
            if s.startswith(('//','#','*')) and ('example' in low or 'test' in low): continue
            for name,pat in PATTERNS.items():
                if re.search(pat,line,re.I): findings.append((name,f,i,s[:160]))
    if findings:
        code=0; print(f'SECURITY PATTERN SCAN: {len(findings)} findings')
        for name,f,i,s in findings:
            print(f'[{name}] {f}:{i} :: {s}')
            if name.startswith('HIGH'): code=1
        return code
    print('Security pattern scan passed.')
    return 0
if __name__=='__main__': raise SystemExit(main())
