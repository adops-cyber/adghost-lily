#!/usr/bin/env bash
set -euo pipefail
SESSION_ID="sess-$(date +%Y%m%d-%H%M%S)"
echo "AI Session Startup v2.1"
echo "Session ID: $SESSION_ID"
python3 - <<'PY'
import json, pathlib
for label,path in [('handoff','.memory/session-handoff.json'),('registry','.memory/file-registry.json'),('change log','.memory/change-log.json'),('stage','.memory/current-stage.json')]:
    p=pathlib.Path(path); print(f'\n== {label.upper()} ==')
    if not p.exists(): print('missing'); continue
    try: data=json.loads(p.read_text())
    except Exception as e: print('invalid json:',e); continue
    if path.endswith('session-handoff.json'):
        print('previous_session:',data.get('session_id')); print('stage:',data.get('current_stage')); print('warnings:',len(data.get('warnings',[]))); print('pending_files:',len(data.get('files_in_progress',[])))
    elif path.endswith('file-registry.json'):
        files=data.get('files',{}); print('active_files:',sum(1 for v in files.values() if v.get('status')=='active')); print('deprecated_files:',sum(1 for v in files.values() if v.get('status')=='deprecated')); print('pending_changes:',len(data.get('pending_changes',[])))
    elif path.endswith('change-log.json'):
        [print(f"- {c.get('type')} {c.get('file')}: {c.get('reason','')}") for c in data.get('changes',[])[:5]]
    else: print('current_stage:',data.get('current_stage'),data.get('current_stage_name'))
PY
echo ""
echo "REMEMBER: use stage router, scoped references, memory only when relevant, update registry after important changes."
