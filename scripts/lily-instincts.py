#!/usr/bin/env python3
"""Lily continuous-learning hook — instinct extraction.

Distilled from ECC continuous-learning-v2 (see references/99-ingested-ecc-patterns.md,
Concept 3). Runs ONCE at session end (Stop hook), never per-prompt — extraction at
session end is lightweight and doesn't slow the session (ECC's key design ruling).

It reads recent activity from .memory/session-journal.md, derives small
"instincts" (one trigger -> one action, confidence-weighted, domain-tagged), and
merges them into .memory/instincts.md. Those instincts feed the approval-gated
self-improvement loop (scripts/lily-evolve.py / references/100).

Design goals (mirror lily-journal.py):
- Cross-platform pure Python; no bash/jq.
- Fail-open: any error -> exit 0, never block the agent.
- Idempotent per day: one calendar day = one observation window, so a Stop hook
  that fires twice does not inflate the "seen" counts.

Usage:
    python scripts/lily-instincts.py            # manual run, prints a summary
    python scripts/lily-instincts.py Stop        # hook mode, reads event JSON on stdin

Confidence model: rises as a pattern recurs across sessions.
    seen=1 -> 0.30, 2 -> 0.45, 3 -> 0.60, 4 -> 0.75, 5+ -> 0.90 (capped).
A pattern at seen>=2 and confidence>=0.8 is "stable" and eligible to inform an
evolve proposal. User corrections lower confidence (handled by the evolve review,
not auto-detected here).
"""
import sys
import re
import json
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOURNAL = ROOT / ".memory" / "session-journal.md"
INSTINCTS = ROOT / ".memory" / "instincts.md"

CONF_STEP = 0.15
CONF_BASE = 0.30
CONF_MAX = 0.90

# Each detector: id -> (domain, trigger, action, regex, min_hits).
DETECTORS = [
    ("sec-scan-before-commit", "gates",
     "editing code files",
     "run secure-edit-check / security-gate before commit",
     re.compile(r"!!\s*SECURITY", re.IGNORECASE), 1),
    ("checkpoint-long-session", "workflow",
     "session journal passes the context warning",
     "emit [CONTEXT CHECKPOINT], save state to hot-memory.md, start a fresh chat",
     re.compile(r"\[SYSTEM: CONTEXT LIMIT WARNING\]"), 1),
    ("summarize-on-stage-change", "workflow",
     "a stage transition is recorded",
     "compress entries above the marker into hot-memory.md Decisions",
     re.compile(r"===\s*STAGE-TRANSITION\s*==="), 1),
]

# Detect a "hot file": a single file edited many times in the window.
EDIT_LINE = re.compile(r"tool=(?:Write|Edit|MultiEdit|write_to_file|replace_file_content)\b.*?\s(\S+)\s*$")
HOT_FILE_MIN = 5

LINE_RE = re.compile(
    r"-\s*\((?P<domain>[^·]+)·\s*conf\s*(?P<conf>[0-9.]+)\s*·\s*seen\s*(?P<seen>\d+)\s*·\s*(?P<last>[\d-]+)\)\s*"
    r"(?P<text>.*?)\s*<!--id:(?P<id>[^>]+)-->"
)


def _conf(seen):
    return min(CONF_MAX, CONF_BASE + CONF_STEP * (seen - 1))


def _load_existing():
    """Return (instincts dict keyed by id, last_run date string or '')."""
    out = {}
    last_run = ""
    if not INSTINCTS.is_file():
        return out, last_run
    text = INSTINCTS.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"<!--\s*last_run:\s*([\d-]+)\s*-->", text)
    if m:
        last_run = m.group(1)
    for ln in text.splitlines():
        mm = LINE_RE.search(ln)
        if mm:
            out[mm.group("id").strip()] = {
                "domain": mm.group("domain").strip(),
                "conf": float(mm.group("conf")),
                "seen": int(mm.group("seen")),
                "last": mm.group("last").strip(),
                "text": mm.group("text").strip(),
            }
    return out, last_run


def _detect(journal_text):
    """Return list of (id, domain, text) patterns present in this window."""
    found = []
    for iid, domain, trigger, action, rx, min_hits in DETECTORS:
        if len(rx.findall(journal_text)) >= min_hits:
            found.append((iid, domain, f"{trigger} → {action}"))
    # Hot file
    counts = {}
    for ln in journal_text.splitlines():
        m = EDIT_LINE.search(ln)
        if m:
            name = m.group(1).strip()
            if name and "/" not in name and name.endswith(tuple(
                    [".py", ".md", ".ts", ".tsx", ".js", ".json", ".sh", ".css"])):
                counts[name] = counts.get(name, 0) + 1
    if counts:
        top, n = max(counts.items(), key=lambda kv: kv[1])
        if n >= HOT_FILE_MIN:
            slug = re.sub(r"[^a-z0-9]+", "-", top.lower()).strip("-")
            found.append((f"hot-file-{slug}", "workflow",
                          f"frequently editing {top} → consider a fast-path or helper to cut repeat edits"))
    return found


def _render(instincts, today):
    lines = [
        "# Instincts (auto-derived by scripts/lily-instincts.py at session end)",
        "",
        "> Confidence-weighted learned behaviors (ECC continuous-learning model; "
        "references/99). Guidance only — they never auto-edit rules. Stable instincts "
        "(seen≥2, conf≥0.8) feed the approval-gated /lily evolve loop (references/100).",
        f"<!-- last_run: {today} -->",
        "",
    ]
    for iid, d in sorted(instincts.items(), key=lambda kv: (-kv[1]["conf"], kv[0])):
        stable = " ⭐stable" if d["seen"] >= 2 and d["conf"] >= 0.8 else ""
        lines.append(
            f"- ({d['domain']} · conf {d['conf']:.2f} · seen {d['seen']} · {d['last']}) "
            f"{d['text']}{stable} <!--id:{iid}-->"
        )
    return "\n".join(lines) + "\n"


def main():
    try:
        # Hook mode: respect Claude Stop loop-safety; drain stdin so we don't hang.
        if len(sys.argv) > 1:
            try:
                raw = sys.stdin.buffer.read().decode("utf-8-sig", errors="ignore")
                data = json.loads(raw.lstrip("﻿").strip()) if raw.strip() else {}
                if isinstance(data, dict) and data.get("stop_hook_active"):
                    return 0
            except Exception:
                pass

        if not JOURNAL.is_file():
            return 0
        journal_text = JOURNAL.read_text(encoding="utf-8", errors="ignore")
        today = datetime.date.today().isoformat()

        existing, last_run = _load_existing()
        present = _detect(journal_text)

        # Idempotent per day: only increment "seen" once per calendar day.
        increment = (last_run != today)

        for iid, domain, text in present:
            if iid in existing:
                d = existing[iid]
                d["text"] = text  # refresh wording
                d["domain"] = domain
                if increment:
                    d["seen"] += 1
                    d["conf"] = _conf(d["seen"])
                    d["last"] = today
            else:
                existing[iid] = {"domain": domain, "conf": _conf(1),
                                 "seen": 1, "last": today, "text": text}

        INSTINCTS.parent.mkdir(parents=True, exist_ok=True)
        INSTINCTS.write_text(_render(existing, today), encoding="utf-8")

        # Manual run: print a short summary.
        if len(sys.argv) <= 1:
            stable = [i for i, d in existing.items() if d["seen"] >= 2 and d["conf"] >= 0.8]
            print(f"Instincts: {len(existing)} total, {len(stable)} stable. "
                  f"Window patterns this run: {len(present)}. -> {INSTINCTS.relative_to(ROOT).as_posix()}")
    except Exception:
        pass  # fail open
    return 0


if __name__ == "__main__":
    sys.exit(main())
