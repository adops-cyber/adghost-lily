#!/usr/bin/env python3
"""Lily auto-journal hook.

Called by IDE hooks (Cursor / Claude Code / Antigravity) after tool use so the
agent's actions are written to .memory/session-journal.md automatically — a
durable activity doc for easy continuation. Harness-run, so it cannot be skipped
by the model.

Design goals:
- Cross-platform (pure Python; no bash/PowerShell, no jq).
- Fail-open: NEVER block the agent. Any error -> exit 0, no stdout.
- Low-token: trims the journal to the most recent entries.

Usage (from a hook config):
    python scripts/lily-journal.py <eventLabel>      # reads event JSON on stdin

mac/Linux: if `python` is Python 2 or missing, change the command to `python3`.
"""
import sys
import json
import subprocess
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOURNAL = ROOT / ".memory" / "session-journal.md"
MAX_LINES = 300  # keep the journal small; older lines are trimmed.
SECURE_CHECK = ROOT / "scripts" / "secure-edit-check.py"
CODE_SUFFIXES = {
    ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte",
    ".py", ".go", ".java", ".rb", ".php", ".cs",
}


def _secure_scan(target):
    """Run the security enforcement check on an edited code file.

    Returns a short journal note ('' if clean / not applicable). Also prints a
    visible warning to stderr so the AI sees vulnerabilities WHILE writing.
    Fail-open: any error returns '' and never blocks the agent.
    """
    try:
        p = Path(target)
        if not p.is_file() or p.suffix.lower() not in CODE_SUFFIXES:
            return ""
        if not SECURE_CHECK.is_file():
            return ""
        r = subprocess.run(
            [sys.executable, str(SECURE_CHECK), "--quiet", str(p)],
            capture_output=True, text=True, timeout=60,
        )
        if r.returncode != 0:
            sys.stderr.write(
                f"\n[Lily] SECURITY: vulnerability in {p.name} - fix before commit "
                f"(references/96-secure-coding-rules.md):\n{r.stdout}\n"
            )
            return f"  !! SECURITY: {p.name} flagged by secure-edit-check (fix before commit)"
    except Exception:
        pass
    return ""

FILE_KEYS = ("file_path", "filePath", "path", "target_file", "file")
CMD_KEYS = ("command", "cmd", "shell_command", "commandLine")
NAME_KEYS = ("tool_name", "toolName", "name", "tool")


def _dig(obj, keys):
    """Find the first matching key anywhere in a nested dict/list."""
    if isinstance(obj, dict):
        for k in keys:
            if k in obj and isinstance(obj[k], (str, int, float)):
                return str(obj[k])
        for v in obj.values():
            r = _dig(v, keys)
            if r:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = _dig(v, keys)
            if r:
                return r
    return ""


def _short(s, n=120):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[: n - 1] + "…"


def main():
    try:
        event = sys.argv[1] if len(sys.argv) > 1 else "event"
        raw = ""
        try:
            # Read BYTES and decode utf-8-sig so the BOM is stripped regardless of
            # the console encoding (Windows decodes the BOM as cp1252 'ï»¿' via
            # sys.stdin.read(), which then breaks json.loads).
            raw = sys.stdin.buffer.read().decode("utf-8-sig", errors="ignore")
        except Exception:
            try:
                raw = sys.stdin.read()
            except Exception:
                raw = ""
        # IDE hooks (Cursor on Windows) deliver the JSON payload with a UTF-8 BOM
        # prefix; json.loads() rejects it. Strip BOM + whitespace before parsing,
        # else every payload fails and file/command detail is lost.
        raw = raw.lstrip("\ufeff").strip()
        data = {}
        if raw:
            try:
                data = json.loads(raw)
            except Exception:
                data = {}

        # Loop-safety for Claude Stop hooks: never re-trigger.
        if isinstance(data, dict) and data.get("stop_hook_active"):
            return 0

        tool = _dig(data, NAME_KEYS)
        target = _dig(data, FILE_KEYS)
        command = _dig(data, CMD_KEYS)
        detail = ""
        if target:
            try:
                detail = Path(target).name
            except Exception:
                detail = _short(target, 60)
        elif command:
            detail = _short(command, 90)

        now = datetime.datetime.now()
        stamp = now.strftime("%H:%M:%S")
        day = now.strftime("%Y-%m-%d")

        line_bits = [f"- {stamp} [{event}]"]
        if tool:
            line_bits.append(f"tool={tool}")
        if detail:
            line_bits.append(detail)
        line = " ".join(line_bits)

        # While-writing enforcement: scan the just-edited code file for vulns.
        sec_note = _secure_scan(target) if target else ""
        if sec_note:
            line = line + "\n" + sec_note

        JOURNAL.parent.mkdir(parents=True, exist_ok=True)
        existing = ""
        if JOURNAL.exists():
            existing = JOURNAL.read_text(encoding="utf-8", errors="ignore")

        if not existing:
            existing = "# Session Journal (auto-written by Lily hooks)\n\n> Durable activity log. Read on continuation. Not a substitute for hot-memory.md decisions.\n"

        day_header = f"## {day}"
        if day_header not in existing:
            existing = existing.rstrip() + f"\n\n{day_header}\n"

        existing = existing.rstrip() + "\n" + line + "\n"

        # Trim to keep tokens low: preserve header + last MAX_LINES content lines.
        lines = existing.splitlines()
        if len(lines) > MAX_LINES + 5:
            head = lines[:4]
            tail = lines[-(MAX_LINES):]
            existing = "\n".join(head + ["", "<!-- older entries trimmed -->"] + tail) + "\n"

        JOURNAL.write_text(existing, encoding="utf-8")
    except Exception:
        # Fail open no matter what.
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
