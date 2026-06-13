#!/usr/bin/env bash
set -euo pipefail
NOTES="${1:-}"; mkdir -p .memory
python3 - "$NOTES" <<'PY'
import json, pathlib, datetime, sys, os
notes=sys.argv[1]; now=datetime.datetime.utcnow().replace(microsecond=0).isoformat()+'Z'
def load(path, default):
    p=pathlib.Path(path)
    try: return json.loads(p.read_text()) if p.exists() else default
    except Exception: return default
registry=load('.memory/file-registry.json',{'files':{},'pending_changes':[]}); changelog=load('.memory/change-log.json',{'changes':[]}); stage=load('.memory/current-stage.json',{'current_stage':'unknown'})
deprecated=[{'file':p,'replaced_by':i.get('replaced_by'),'reason':i.get('reason')} for p,i in registry.get('files',{}).items() if i.get('status')=='deprecated']
handoff={'session_id':os.environ.get('AI_SESSION_ID','sess-'+now.replace(':','').replace('-','')),'ended_at':now,'current_stage':stage.get('current_stage','unknown'),'session_notes':notes,'files_in_progress':registry.get('pending_changes',[]),'recent_changes':[c.get('id') for c in changelog.get('changes',[])[:10]],'deprecated_files':deprecated,'warnings':[],'next_session_recommendations':['Run ./scripts/ai-session-startup.sh','Use scoped references','Continue from current stage']}
if deprecated: handoff['warnings'].append('Deprecated files exist; avoid old versions')
if registry.get('pending_changes'): handoff['warnings'].append(f"{len(registry.get('pending_changes'))} pending file updates")
pathlib.Path('.memory/session-handoff.json').write_text(json.dumps(handoff,indent=2)+'\n')
print('Session handoff saved: .memory/session-handoff.json'); print('Stage:',handoff['current_stage']); print('Recent changes:',len(handoff['recent_changes']))
PY
