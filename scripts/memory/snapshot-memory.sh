#!/usr/bin/env bash
# snapshot-memory.sh
# Save a safe JSON snapshot of current project state.
# Usage: scripts/memory/snapshot-memory.sh "description" [memory-dir]

set -euo pipefail

DESCRIPTION="${1:-manual snapshot}"
MEMORY_DIR="${2:-.skill/memory}"
SNAPSHOT_DIR="$MEMORY_DIR/snapshots"
mkdir -p "$SNAPSHOT_DIR"

python3 - "$DESCRIPTION" "$MEMORY_DIR" "$SNAPSHOT_DIR" <<'PY'
import json, subprocess, sys, datetime
from pathlib import Path

def cmd(args, default=""):
    try:
        return subprocess.check_output(args, stderr=subprocess.DEVNULL, text=True).strip()
    except Exception:
        return default

def count_files(root, pattern="*"):
    p = Path(root)
    if not p.exists():
        return 0
    return sum(1 for x in p.rglob(pattern) if x.is_file())

description, memory_dir, snapshot_dir = sys.argv[1:4]
memory = Path(memory_dir)
snapshots = Path(snapshot_dir)
now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
project_memory = memory / "knowledge" / "project.json"
stage = "unknown"
progress = "unknown"
if project_memory.exists():
    try:
        data = json.loads(project_memory.read_text())
        stage = data.get("project", {}).get("stage", "unknown")
        progress = data.get("project", {}).get("stage_progress", "unknown")
    except Exception:
        pass
snapshot = {
    "description": description,
    "timestamp": now.isoformat(),
    "git": {
        "commit": cmd(["git", "rev-parse", "HEAD"], "none"),
        "branch": cmd(["git", "branch", "--show-current"], "unknown"),
        "commit_count": cmd(["git", "rev-list", "--count", "HEAD"], "0"),
        "last_commit_message": cmd(["git", "log", "-1", "--pretty=%B"], "")[:500],
    },
    "project": {
        "stage": stage,
        "stage_progress": progress,
        "files_count": count_files("src"),
        "test_files_count": count_files("tests", "*.test.*") + count_files("tests", "*.spec.*"),
    },
    "memory_files": sorted(str(p) for p in memory.rglob("*.json")) if memory.exists() else [],
}
out = snapshots / (now.strftime("%Y-%m-%dT%H-%M-%SZ") + ".json")
out.write_text(json.dumps(snapshot, indent=2) + "\n")
print(f"Snapshot saved: {out}")
print(f"Stage: {stage} ({progress}%)")
PY
