#!/usr/bin/env python3
"""check-minimal-diff.py - Ponytail minimal-diff discipline gate (overbuild blocker).

Enforces the "lazy senior dev" rule for BUG FIXES: a fix should be the smallest safe
diff that reuses existing code - not a pile of new lines or a brand-new utility file.

Rule (references/103-ingested-ponytail-patterns.md):
  If the change is a BUG FIX and it either
    - adds more than MAX_FIX_LINES lines, or
    - creates a brand-new utility/helper file (utils.ts, helpers.py, ...),
  then FAIL (exit 1). Features and refactors are EXEMPT - they may legitimately grow.

Intent (bug fix vs feature/refactor) is read, in order, from:
  --message "<msg>"  ->  a commit-msg file passed as an arg (commit-msg hook)  ->
  .git/COMMIT_EDITMSG  ->  the current branch name.
Only an explicit feature/refactor bypasses the gate; "unknown" intent is treated
as a fix and evaluated, so a plain commit (no conventional prefix) cannot bypass it.

Diff source: staged changes if any (`git diff --cached`), else the working tree
vs HEAD (`git diff HEAD`) - so it is useful both at commit time and from /lily verify.

Usage:
  python scripts/check-minimal-diff.py                       # check current diff
  python scripts/check-minimal-diff.py --message "fix: null guard"
  python scripts/check-minimal-diff.py --quiet
  python scripts/check-minimal-diff.py .git/COMMIT_EDITMSG   # commit-msg hook ($1)

Exit codes: 0 = ok / not a bug fix / exempt / no git, 1 = overbuild detected.
Defensive + advisory: it reads git only and never edits code.
"""
from __future__ import annotations
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MAX_FIX_LINES = 50
REF = "references/103-ingested-ponytail-patterns.md"
FAIL_LINE = f"FAIL: Overbuilding detected. Reuse existing code. See {REF}."

# A newly added file whose basename is a generic utility/helper bucket.
HELPER_RE = re.compile(r"(?:^|[/._-])(utils?|helpers?)\.[A-Za-z0-9]+$", re.I)
# Conventional-commit type prefix, e.g. "fix:", "feat(api)!:".
CONV_RE = re.compile(r"^\s*([A-Za-z]+)(?:\([^)]*\))?!?:")
FIX_KW = re.compile(r"\b(fix|bug|hotfix)", re.I)
FEATURE_KW = re.compile(r"\b(feat|feature|refactor)", re.I)


def git(*args):
    """Run a git command from the repo root; return stdout or None on failure."""
    try:
        p = subprocess.run(
            ["git", *args], cwd=str(ROOT),
            capture_output=True, text=True, timeout=30,
        )
        if p.returncode != 0:
            return None
        return p.stdout
    except Exception:
        return None


def classify(msg: str) -> str:
    """Return 'bugfix', 'feature', or 'unknown' from a commit message."""
    msg = (msg or "").strip()
    if not msg:
        return "unknown"
    first = msg.splitlines()[0]
    m = CONV_RE.match(first)
    if m:
        t = m.group(1).lower()
        if t in ("fix", "bugfix", "hotfix"):
            return "bugfix"
        return "feature"  # feat/refactor/perf/chore/docs/... are exempt
    if FEATURE_KW.search(msg):  # feature wins ties - never block real features
        return "feature"
    if FIX_KW.search(msg):
        return "bugfix"
    return "unknown"


def get_message(explicit, paths) -> str:
    if explicit:
        return explicit
    for a in paths:  # commit-msg hook passes the message file as an arg
        p = Path(a)
        if p.is_file():
            try:
                return p.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                pass
    cem = ROOT / ".git" / "COMMIT_EDITMSG"
    if cem.is_file():
        try:
            txt = cem.read_text(encoding="utf-8", errors="ignore").strip()
            if txt:
                return txt
        except Exception:
            pass
    return ""


def branch_intent() -> str:
    br = git("rev-parse", "--abbrev-ref", "HEAD")
    if not br:
        return "unknown"
    b = br.strip().lower()
    if re.search(r"(^|/)(fix|bug|bugfix|hotfix)", b):
        return "bugfix"
    if re.search(r"(^|/)(feat|feature|refactor)", b):
        return "feature"
    return "unknown"


def diff_args():
    staged = git("diff", "--cached", "--name-only")
    if staged and staged.strip():
        return ["--cached"]
    if git("rev-parse", "--verify", "HEAD") is not None:
        return ["HEAD"]
    return None  # no commits yet / not a repo


def added_lines(dargs) -> int:
    out = git("diff", *dargs, "--numstat") or ""
    total = 0
    for line in out.splitlines():
        parts = line.split("\t")
        if len(parts) >= 3 and parts[0].isdigit():
            total += int(parts[0])
    return total


def added_files(dargs):
    out = git("diff", *dargs, "--name-status") or ""
    files = []
    for line in out.splitlines():
        parts = line.split("\t")
        if parts and parts[0].startswith("A") and len(parts) >= 2:
            files.append(parts[-1].strip())
    return files


def main():
    argv = sys.argv[1:]
    quiet = "--quiet" in argv
    rest = [a for a in argv if a != "--quiet"]
    explicit = None
    paths = []
    i = 0
    while i < len(rest):
        if rest[i] == "--message" and i + 1 < len(rest):
            explicit = rest[i + 1]
            i += 2
            continue
        paths.append(rest[i])
        i += 1

    if git("rev-parse", "--is-inside-work-tree") is None:
        if not quiet:
            print("minimal-diff: not a git repo; skipped.")
        return 0

    intent = classify(get_message(explicit, paths))
    if intent == "unknown":
        intent = branch_intent()

    # Only an explicit feature/refactor bypasses the overbuild gate. "unknown"
    # (e.g. a plain GitHub Desktop commit with no conventional prefix) is treated
    # as a fix until proven otherwise, so the gate cannot be silently bypassed.
    if intent == "feature":
        if not quiet:
            print("minimal-diff: PASS (feature/refactor change - overbuild check applies to fixes).")
        return 0

    dargs = diff_args()
    if not dargs:
        if not quiet:
            print("minimal-diff: PASS (no diff to evaluate).")
        return 0

    added = added_lines(dargs)
    helpers = [f for f in added_files(dargs) if HELPER_RE.search(f.replace("\\", "/"))]

    reasons = []
    if added > MAX_FIX_LINES:
        reasons.append(f"diff adds +{added} lines (> {MAX_FIX_LINES} for a fix)")
    if helpers:
        reasons.append("new utility/helper file(s): " + ", ".join(helpers))

    if reasons:
        print(FAIL_LINE)
        for r in reasons:
            print(f"  - {r}")
        print("  A fix should reuse existing code, not add bulk. Downsize the diff,")
        print("  or if this is real new functionality, use a `feat:` / `refactor:` commit.")
        return 1

    label = "bug fix" if intent == "bugfix" else "unclassified change (treated as fix)"
    if not quiet:
        print(f"minimal-diff: PASS ({label}, +{added} lines, no new helper files).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
