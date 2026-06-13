#!/usr/bin/env bash
set -euo pipefail
TARGET="${1:-.}"; FORMAT="human"
[ "${1:-}" = "--json" ] && { FORMAT="json"; TARGET="${2:-.}"; }
[ "${2:-}" = "--json" ] && FORMAT="json"
python3 - "$TARGET" "$FORMAT" <<'PY'
import sys,pathlib,re,json
target=pathlib.Path(sys.argv[1]); fmt=sys.argv[2]
patterns=[('BAN','uses pure black',re.compile(r'#[0]{3,6}\b|rgb\(0,\s*0,\s*0\)',re.I)),('BAN','uses pure white',re.compile(r'#[fF]{3,6}\b|rgb\(255,\s*255,\s*255\)',re.I)),('WARN','transition all',re.compile(r'transition\s*:\s*all',re.I)),('WARN','motion without reduced-motion check candidate',re.compile(r'animation\s*:|@keyframes|framer-motion|gsap',re.I)),('WARN','inline style usage',re.compile(r'style=\{\{',re.I)),('WARN','clickable div',re.compile(r'<div[^>]+onClick=',re.I)),('WARN','image without alt candidate',re.compile(r'<img(?![^>]*\balt=)',re.I))]
exts={'.tsx','.jsx','.css','.scss','.html','.astro','.vue','.svelte','.mdx'}
files=[target] if target.is_file() else [p for p in target.rglob('*') if p.suffix in exts and 'node_modules' not in p.parts]
results=[]
for p in files:
    try: text=p.read_text(errors='ignore')
    except Exception: continue
    for sev,msg,rx in patterns:
        if rx.search(text): results.append({'severity':sev,'file':str(p),'message':msg})
if fmt=='json': print(json.dumps({'violations':results},indent=2))
else:
    if not results: print('No UI/UX anti-patterns detected.'); sys.exit(0)
    print(f'UI/UX anti-pattern report: {len(results)} findings')
    for r in results[:100]: print(f"[{r['severity']}] {r['file']} — {r['message']}")
sys.exit(1 if any(r['severity']=='BAN' for r in results) else 0)
PY
