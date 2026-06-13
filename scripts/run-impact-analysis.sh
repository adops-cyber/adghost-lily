#!/usr/bin/env bash
set -euo pipefail
CHANGED="${1:-}"; [ -n "$CHANGED" ] || { echo "Usage: $0 <changed-file>" >&2; exit 2; }
python3 - "$CHANGED" <<'PY'
import json, pathlib, sys, datetime
changed=sys.argv[1]; regp=pathlib.Path('.memory/file-registry.json')
registry=json.loads(regp.read_text()) if regp.exists() else {'files':{},'pending_changes':[]}
files=list(registry.get('files',{}).keys()) or [str(p) for p in pathlib.Path('.').rglob('*') if p.is_file() and '.git' not in p.parts and '.memory' not in p.parts]
def module(path):
    parts=path.split('/')
    for x in ('auth','api','db','database','components','hooks','routes','services','security','ui','styles','tests'):
        if x in parts or any(part.startswith(x) for part in parts): return x
    return parts[0] if parts else ''
cm=module(changed); stem=pathlib.Path(changed).stem; impacts=[]
for f in files:
    if f==changed: continue
    fm=module(f); reason=None; priority='low'
    if fm==cm and cm: reason=f'same module ({cm})'; priority='high'
    elif stem and stem.lower() in pathlib.Path(f).stem.lower(): reason=f'related name to {stem}'; priority='medium'
    elif cm=='auth' and fm in {'api','routes','middleware','hooks','security'}: reason='auth change can affect access flow'; priority='high'
    elif cm in {'db','database'} and fm in {'api','routes','services','tests'}: reason='database change can affect API/services/tests'; priority='high'
    elif cm=='api' and fm in {'components','hooks','tests'}: reason='API change can affect frontend/tests'; priority='medium'
    if reason: impacts.append({'file':f,'priority':priority,'reason':reason})
order={'high':0,'medium':1,'low':2}; impacts.sort(key=lambda x:(order[x['priority']],x['file']))
print('Impact analysis for:',changed)
if not impacts: print('No direct impact detected. Review tests/docs manually.'); sys.exit(0)
for i in impacts[:50]: print(f"[{i['priority'].upper()}] {i['file']} — {i['reason']}")
registry.setdefault('pending_changes',[]); now=datetime.datetime.utcnow().replace(microsecond=0).isoformat()+'Z'
for i in impacts:
    if i['priority']=='high': registry['pending_changes'].append({'file':i['file'],'change_type':'pending_review','reason':i['reason']+f' due to {changed}','depends_on':[changed],'planned_by':'impact-analysis','planned_at':now})
if regp.exists(): regp.write_text(json.dumps(registry,indent=2)+'\n')
PY
