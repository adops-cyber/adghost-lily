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
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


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
    print(f"Interpreter detected: {interp}")
    for w in written:
        print(f"  wrote {w}")
    print("Hooks ready. Cursor reloads on save; restart Claude Code / Antigravity to load.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
