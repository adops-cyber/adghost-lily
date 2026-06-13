#!/usr/bin/env bash
set -euo pipefail
TARGET_FILE="${1:-}"; REGISTRY=".memory/file-registry.json"; SHADOW=".memory/shadow-index.json"
[ -n "$TARGET_FILE" ] || { echo "Usage: $0 <file-path>" >&2; exit 2; }
python3 - "$TARGET_FILE" "$REGISTRY" "$SHADOW" <<'PY'
import json, sys, pathlib
file, registry_path, shadow_path = sys.argv[1:4]
regp=pathlib.Path(registry_path)
if not regp.exists(): print('STATUS: unknown\nACTION: proceed_with_caution'); sys.exit(0)
registry=json.loads(regp.read_text())
shadow=json.loads(pathlib.Path(shadow_path).read_text()) if pathlib.Path(shadow_path).exists() else {'shadow_index':{}}
info=registry.get('files',{}).get(file)
if info is None:
    for logical,val in shadow.get('shadow_index',{}).items():
        if isinstance(val,dict) and val.get('current')==file:
            print(f'INFO: file maps from logical key {logical}\nSTATUS: active\nACTION: read_allowed'); sys.exit(0)
    print('STATUS: unknown\nACTION: add_to_registry_after_reading'); sys.exit(0)
status=info.get('status','unknown'); print('STATUS:', status)
if status in {'deprecated','deleted'}:
    print('ACTION:', 'read_replacement_instead' if info.get('replaced_by') else 'do_not_read')
    if info.get('reason'): print('REASON:', info['reason'])
    if info.get('replaced_by'): print('REPLACED_BY:', info['replaced_by'])
    sys.exit(1)
print('ACTION: read_allowed')
for key in ('last_modified','lines','checksum'):
    if key in info: print(f'{key.upper()}: {info[key]}')
PY
