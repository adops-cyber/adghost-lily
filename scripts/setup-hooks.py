#!/usr/bin/env python3
"""Write IDE journal-hook configs with the correct Python interpreter for THIS machine.

Solves the cross-platform problem: Windows usually has `python` (not `python3`),
mac/Linux usually have `python3` (not `python`). This detects what actually
resolves here and writes matching configs for Cursor, Claude Code, and Antigravity.

Run once per machine:
    python  scripts/setup-hooks.py     (Windows)
    python3 scripts/setup-hooks.py     (mac/Linux)
"""
import json
import os
import stat
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

GIT_HOOK_MARK = "Lily security pre-commit"
GIT_HOOK_TEMPLATE = """#!/bin/sh
# {mark}: block commits that contain vulnerabilities or secrets.
# Bypass (not recommended): git commit --no-verify
FAILED=0
FILES=$(git diff --cached --name-only --diff-filter=ACM)
for f in $FILES; do
  case "$f" in
    *.js|*.jsx|*.ts|*.tsx|*.mjs|*.cjs|*.vue|*.svelte|*.py|*.go|*.java|*.rb|*.php|*.cs)
      [ -f "$f" ] || continue
      {interp} scripts/secure-edit-check.py --quiet "$f" || FAILED=1
      ;;
  esac
done
if [ "$FAILED" -ne 0 ]; then
  echo ""
  echo "Commit BLOCKED by Lily security check. Fix findings above"
  echo "(see references/96-secure-coding-rules.md), then re-commit."
  exit 1
fi
exit 0
"""


def install_git_hook(interp):
    """Write .git/hooks/pre-commit to block vulnerable/secret commits.

    Safe: only writes if there's no foreign pre-commit hook already. Returns a
    status string for the report.
    """
    git_dir = ROOT / ".git"
    if not git_dir.is_dir():
        return "git pre-commit: skipped (not a git repo)"
    hook = git_dir / "hooks" / "pre-commit"
    if hook.exists():
        try:
            if GIT_HOOK_MARK not in hook.read_text(encoding="utf-8", errors="ignore"):
                return ("git pre-commit: SKIPPED (a non-Lily pre-commit hook exists; "
                        "merge manually or remove it, then re-run)")
        except Exception:
            return "git pre-commit: skipped (could not read existing hook)"
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text(GIT_HOOK_TEMPLATE.format(mark=GIT_HOOK_MARK, interp=interp),
                    encoding="utf-8", newline="\n")
    try:
        hook.chmod(hook.stat().st_mode | stat.S_IEXEC | stat.S_IXGRP | stat.S_IXOTH)
    except Exception:
        pass
    return "git pre-commit: installed (.git/hooks/pre-commit)"


def pick_interpreter():
    order = ["python", "py"] if os.name == "nt" else ["python3", "python"]
    for token in order:
        if shutil.which(token):
            return token
    # Fall back to however this script was launched.
    return "python" if os.name == "nt" else "python3"


def cmd(interp, event):
    return f"{interp} scripts/lily-journal.py {event}"


def write(path: Path, data: dict, merge_key=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    if merge_key and path.exists():
        try:
            existing = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(existing, dict):
                existing[merge_key] = data[merge_key]
                data = existing
        except Exception:
            pass
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return path.relative_to(ROOT).as_posix()


def main():
    interp = pick_interpreter()

    cursor = {
        "version": 1,
        "hooks": {
            "afterFileEdit": [{"command": cmd(interp, "afterFileEdit")}],
            "afterShellExecution": [{"command": cmd(interp, "afterShellExecution")}],
            "stop": [{"command": cmd(interp, "stop")}],
        },
    }
    claude = {
        "hooks": {
            "PostToolUse": [
                {
                    "matcher": "Write|Edit|MultiEdit|Bash",
                    "hooks": [{"type": "command", "command": cmd(interp, "PostToolUse")}],
                }
            ],
            "Stop": [{"hooks": [{"type": "command", "command": cmd(interp, "Stop")}]}],
        }
    }
    antigravity = {
        "lily-journal": {
            "PostToolUse": [
                {
                    "matcher": "write_to_file|replace_file_content|multi_replace_file_content|run_command",
                    "hooks": [
                        {"type": "command", "command": cmd(interp, "PostToolUse"), "timeout": 10}
                    ],
                }
            ]
        }
    }

    written = [
        write(ROOT / ".cursor" / "hooks.json", cursor),
        write(ROOT / ".claude" / "settings.json", claude, merge_key="hooks"),
        write(ROOT / ".agents" / "hooks.json", antigravity),
    ]
    git_status = install_git_hook(interp)
    print(f"Interpreter detected: {interp}")
    for w in written:
        print(f"  wrote {w}")
    print(f"  {git_status}")
    print("Hooks ready. Cursor reloads on save; restart Claude Code / Antigravity to load.")
    print("Per-edit + pre-commit security enforcement is now active.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
