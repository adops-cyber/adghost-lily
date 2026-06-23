#!/usr/bin/env python3
"""Lily self-improvement engine — the Evolution Loop backbone.

See references/100-self-improvement-engine.md. This script is the Audit + Identify
+ Propose stages. It is READ-ONLY: it proposes a self-rewrite and computes its
token impact, but NEVER writes the rewrite. Applying the diff requires explicit
user approval (the model applies it only after the user says yes).

Loop:
  1. Audit   - read the last 5 sessions of .memory/session-journal.md + .memory/instincts.md
  2. Identify - rank recurring bottlenecks, pick the single highest-leverage one
  3. Propose - build a minimal unified diff against references/ (default) or SKILL.md,
               and print the token impact (+X to target, -Y reclaimed -> net Z)

Usage:
    python scripts/lily-evolve.py            # human-readable proposal
    python scripts/lily-evolve.py --json     # machine-readable summary

Hard rules enforced by the model on approval (not here): gates are never weakened,
SKILL.md net byte delta <= 0, one change per run.
"""
import sys
import re
import difflib
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOURNAL = ROOT / ".memory" / "session-journal.md"
INSTINCTS = ROOT / ".memory" / "instincts.md"
SKILL = ROOT / "skills/adghost-lily/SKILL.md"

WINDOW_SESSIONS = 5
TODAY = datetime.date.today().isoformat()


def _tok(s):
    """Rough token estimate: ~4 chars/token."""
    return max(0, round(len(s) / 4))


def _recent_window(text):
    """Slice the journal to roughly the last WINDOW_SESSIONS day-headers."""
    lines = text.splitlines()
    idxs = [i for i, l in enumerate(lines) if re.match(r"^##\s+\d{4}-\d{2}-\d{2}", l)]
    if len(idxs) > WINDOW_SESSIONS:
        return "\n".join(lines[idxs[-WINDOW_SESSIONS]:])
    return text


def gather_signals():
    """Return ranked bottleneck candidates from real journal/instinct data."""
    cands = []
    jtext = ""
    if JOURNAL.is_file():
        jtext = _recent_window(JOURNAL.read_text(encoding="utf-8", errors="ignore"))

    sec = len(re.findall(r"!!\s*SECURITY", jtext, re.IGNORECASE))
    if sec >= 3:
        cands.append({
            "id": "gate-failure-security",
            "kind": "repeated gate failure",
            "count": sec,
            "evidence": f"{sec} security-scan flags in the last {WINDOW_SESSIONS} sessions",
            "target": ROOT / "references/96-secure-coding-rules.md",
            "line": f"- (evolve {TODAY}) Recurring secure-edit-check flags: validate + parameterize "
                    f"at write time; do not defer to the commit hook.",
        })

    ctx = len(re.findall(r"\[SYSTEM: CONTEXT LIMIT WARNING\]", jtext))
    if ctx >= 2:
        cands.append({
            "id": "token-waste-context",
            "kind": "token waste on long sessions",
            "count": ctx,
            "evidence": f"{ctx} context-limit warnings in the last {WINDOW_SESSIONS} sessions",
            "target": ROOT / "references/97-zero-command-ux.md",
            "line": f"- (evolve {TODAY}) Sessions repeatedly bloat past the warning line — "
                    f"checkpoint to hot-memory.md earlier, at the first finished stage.",
        })

    # Promotable instincts (seen>=2, conf>=0.8) not yet encoded as a rule.
    if INSTINCTS.is_file():
        itext = INSTINCTS.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(
                r"-\s*\(([^·]+)·\s*conf\s*([0-9.]+)\s*·\s*seen\s*(\d+)[^)]*\)\s*(.*?)\s*(?:⭐stable)?\s*<!--id:([^>]+)-->",
                itext):
            domain, conf, seen, text, iid = m.groups()
            if float(conf) >= 0.8 and int(seen) >= 2:
                cands.append({
                    "id": f"promote-{iid.strip()}",
                    "kind": "promotable instinct",
                    "count": int(seen),
                    "evidence": f"instinct '{iid.strip()}' stable (seen {seen}, conf {conf})",
                    "target": ROOT / "references/100-self-improvement-engine.md",
                    "line": f"- (evolve {TODAY}) Encode stable instinct: {text.strip()}",
                })

    cands.sort(key=lambda c: c["count"], reverse=True)
    return cands


def build_proposal(cand):
    """Return (rel_target, diff_text, added_tok, reclaimed_tok)."""
    target = cand["target"]
    rel = target.relative_to(ROOT).as_posix()
    old = target.read_text(encoding="utf-8", errors="ignore") if target.is_file() else ""
    anchor = "\n## Evolve proposals (pending approval)\n"
    new_line = cand["line"] + "\n"
    if anchor.strip() in old:
        new = old.rstrip() + "\n" + new_line
    else:
        new = old.rstrip() + "\n" + anchor + new_line
    diff = "".join(difflib.unified_diff(
        old.splitlines(keepends=True), new.splitlines(keepends=True),
        fromfile=f"a/{rel}", tofile=f"b/{rel}", n=2))
    added = _tok(new) - _tok(old)
    reclaimed = 0  # appends to a reference; SKILL.md untouched -> no offset needed.
    return rel, diff, added, reclaimed


def main():
    as_json = "--json" in sys.argv
    cands = gather_signals()

    if not cands:
        msg = ("ANSWER ONLY\n[EVOLVE] No high-confidence bottleneck in the last "
               f"{WINDOW_SESSIONS} sessions. Nothing to propose — keep building.")
        print('{"bottleneck": null}' if as_json else msg)
        return 0

    top = cands[0]
    rel, diff, added, reclaimed = build_proposal(top)
    skill_delta = added if rel == SKILL.relative_to(ROOT).as_posix() else 0
    net = added - reclaimed

    if as_json:
        import json as _j
        print(_j.dumps({
            "bottleneck": top["kind"], "id": top["id"], "evidence": top["evidence"],
            "target": rel, "added_tokens": added, "reclaimed_tokens": reclaimed,
            "net_tokens": net, "skill_delta": skill_delta,
        }))
        return 0

    print("NEEDS YOUR APPROVAL")
    print(f"[EVOLVE] Bottleneck: {top['kind']}. Evidence: {top['evidence']}. "
          f"Fix: append clarification to {rel}.")
    print("--- proposed diff ---")
    print(diff if diff.strip() else "(no change)")
    print("--- token impact ---")
    impact = f"+{added} tokens to {rel}"
    if reclaimed:
        impact += f", -{reclaimed} reclaimed"
    impact += f" -> net {'+' if net >= 0 else ''}{net} tokens."
    if skill_delta > 0:
        impact += (f" WARNING: target is SKILL.md (+{skill_delta} tokens) — must offset "
                   f"by compressing >= that many bytes elsewhere (net SKILL.md <= 0).")
    print(impact)
    print("Approve to apply (Lily will apply the diff, sync SKILL.md copies if "
          "touched, then run check-lily-install.py).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
