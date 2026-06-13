#!/usr/bin/env bash
set -euo pipefail
FILE="${1:-}"; ACTION="${2:-modified}"; REASON="${3:-}"; REPLACES="${4:-}"
[ -n "$FILE" ] || { echo "Usage: $0 <file> <created|modified|deprecated|deleted> [reason] [replaces]" >&2; exit 2; }
mkdir -p .memory
python3 - "$FILE" "$ACTION" "$REASON" "$REPLACES" <<'PY'
import json, sys, pathlib, hashlib, datetime, uuid
file, action, reason, replaces=sys.argv[1:5]
now=datetime.datetime.utcnow().replace(microsecond=0).isoformat()+'Z'
regp=pathlib.Path('.memory/file-registry.json'); logp=pathlib.Path('.memory/change-log.json'); shadowp=pathlib.Path('.memory/shadow-index.json')
registry=json.loads(regp.read_text()) if regp.exists() else {'version':'2.1','last_updated':'','session_id':'','files':{},'pending_changes':[],'deleted_files':[]}
changelog=json.loads(logp.read_text()) if logp.exists() else {'changes':[]}
shadow=json.loads(shadowp.read_text()) if shadowp.exists() else {'shadow_index':{}}
p=pathlib.Path(file)
if action!='deleted' and not p.exists(): print(f'ERROR: {file} does not exist', file=sys.stderr); sys.exit(1)
checksum=''; lines=0
if p.exists() and p.is_file():
    data=p.read_bytes(); checksum=hashlib.sha256(data).hexdigest(); lines=len(data.splitlines())
files=registry.setdefault('files',{})
if action=='deleted':
    prev=files.pop(file,None); registry.setdefault('deleted_files',[]).append({'path':file,'deleted_at':now,'reason':reason,'previous':prev})
elif action=='deprecated':
    info=files.setdefault(file,{}); info.update({'status':'deprecated','last_modified':now,'reason':reason,'do_not_use':True})
    if replaces: info['replaced_by']=replaces
else:
    existing=files.get(file,{})
    info={**existing,'status':'active','created_at':existing.get('created_at',now),'last_modified':now,'change_type':action,'reason':reason or existing.get('reason',''),'checksum':checksum,'lines':lines,'is_tested':False,'quality_gates_passed':False}
    if replaces:
        info['replaces']=[replaces]
        if replaces in files: files[replaces].update({'status':'deprecated','replaced_by':file,'do_not_use':True})
    files[file]=info
registry['last_updated']=now
change={'id':'chg-'+uuid.uuid4().hex[:12],'timestamp':now,'type':action,'file':file,'reason':reason}
if replaces: change['replaces']=replaces
changelog.setdefault('changes',[]).insert(0,change)
regp.write_text(json.dumps(registry,indent=2)+'\n'); logp.write_text(json.dumps(changelog,indent=2)+'\n'); shadowp.write_text(json.dumps(shadow,indent=2)+'\n')
print(f'Updated registry: {file} ({action})')
PY
