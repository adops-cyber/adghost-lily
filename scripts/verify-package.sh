#!/usr/bin/env bash
set -euo pipefail
PKG="${1:-}"; REG="${2:-npm}"; [ -n "$PKG" ] || { echo "Usage: $0 <package> [npm|pypi|cargo|go]" >&2; exit 2; }
case "$REG" in
 npm)
  command -v npm >/dev/null || { echo 'npm not available'; exit 1; }
  npm view "$PKG" --json | python3 - "$PKG" <<'PY'
import sys,json
requested=sys.argv[1]; pkg=json.loads(sys.stdin.read())
print('RESULT: FOUND'); print('STATUS: pass')
for k in ['name','version','description','license','homepage']: print(f'{k}: {pkg.get(k,"N/A")}')
warn=[]
if pkg.get('name')!=requested: warn.append(f'name mismatch: requested {requested}, found {pkg.get("name")}')
if not pkg.get('description'): warn.append('missing description')
if warn: print('WARNINGS:'); [print(' - '+x) for x in warn]
PY
 ;;
 pypi)
  python3 - "$PKG" <<'PY'
import sys,json,urllib.request
pkg=sys.argv[1]
with urllib.request.urlopen(f'https://pypi.org/pypi/{pkg}/json',timeout=15) as r: data=json.load(r)['info']
print('RESULT: FOUND'); print('STATUS: pass')
for k in ['name','version','summary','license','home_page']: print(f'{k}: {data.get(k,"N/A")}')
PY
 ;;
 cargo)
  python3 - "$PKG" <<'PY'
import sys,json,urllib.request
pkg=sys.argv[1]
with urllib.request.urlopen(f'https://crates.io/api/v1/crates/{pkg}',timeout=15) as r: data=json.load(r)['crate']
print('RESULT: FOUND'); print('STATUS: pass')
for k in ['name','max_version','downloads','description']: print(f'{k}: {data.get(k,"N/A")}')
PY
 ;;
 go) echo "Manual verification recommended: https://pkg.go.dev/$PKG" ;;
 *) echo "Unknown registry: $REG" >&2; exit 2 ;;
esac
