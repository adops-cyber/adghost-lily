#!/usr/bin/env python3
"""check-ui-slop.py - block generic "AI slop" UI in frontend files.

Scans modified (or explicitly named) .tsx/.jsx/.vue/.css/.html files for the
mechanical anti-slop rules in references/ui-ux-design/PRO_UI_STANDARDS.md and
exits non-zero on any violation. Wired into verify-changes.py (frontend gate)
and secure-edit-check.py (per-edit Reflection Loop trigger).

Rules (all FAIL):
  - emoji used as a UI icon
  - pure black (#000) or pure white (#FFF) background
  - harsh box-shadow with no / zero blur radius
  - font-family Inter, Roboto, or Arial
  - transition: all
  - transform: scale(0)
  - <hr> or border-b used as a list divider
  - stock/placeholder image (unsplash / pexels / placeholder)
  - element shares its direct parent's border-radius (nested corners)

Usage:
  python scripts/check-ui-slop.py                # scan git-modified frontend files
  python scripts/check-ui-slop.py <path> [...]   # scan given file(s) / dir(s)
  python scripts/check-ui-slop.py --quiet ...    # only print on findings

Exit codes: 0 = clean, 1 = UI slop detected.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

FRONTEND_EXT = {".tsx", ".jsx", ".vue", ".css", ".html"}
MARKUP_EXT = {".tsx", ".jsx", ".vue", ".html"}
SKIP_DIRS = {
    "node_modules", ".git", "dist", "build", ".next", "out",
    "vendor", "coverage", ".turbo", ".cache",
}
SEE = "See PRO_UI_STANDARDS.md."

# --- emoji (used as icons) --------------------------------------------------
EMOJI_RANGES = [
    (0x1F1E6, 0x1F1FF),  # regional indicators (flags)
    (0x1F300, 0x1FAFF),  # symbols & pictographs / emoji / supplemental
    (0x1F000, 0x1F0FF),  # mahjong / dominoes / cards
    (0x2600, 0x26FF),    # misc symbols
    (0x2700, 0x27BF),    # dingbats
    (0x2B00, 0x2BFF),    # misc symbols & arrows
    (0xFE00, 0xFE0F),    # variation selectors
]
EMOJI_RE = re.compile("[" + "".join(chr(lo) + "-" + chr(hi) for lo, hi in EMOJI_RANGES) + "]")

# --- single-line rules ------------------------------------------------------
RE_BG = re.compile(
    r"(?:backgroundColor|background-color|background)\s*:\s*['\"]?#(?:000(?:000)?|fff(?:fff)?)\b",
    re.I,
)
RE_FONT = re.compile(
    r"(?:font-family|fontFamily)\s*:[^;{}]*\b(?:Inter|Roboto|Arial)\b", re.I
)
RE_TRANS = re.compile(r"transition(?:-property)?\s*:\s*['\"]?all\b", re.I)
RE_SCALE = re.compile(r"\bscale\(\s*0(?:\.0+)?\s*(?:,\s*0(?:\.0+)?\s*)?\)", re.I)
RE_HR = re.compile(r"<hr[\s/>]", re.I)
RE_BORDERB = re.compile(r"\bborder-b\b", re.I)
RE_STOCK = re.compile(
    r"(?:src\s*=\s*['\"][^'\"]*|url\(\s*['\"]?[^'\")]*)(?:unsplash|pexels|placeholder)",
    re.I,
)
RE_SHADOW_HEAD = re.compile(r"box-?shadow\s*:\s*", re.I)


def find_shadow_values(line):
    vals = []
    for m in RE_SHADOW_HEAD.finditer(line):
        rest = line[m.end():]
        q = re.match(r"['\"](.*?)['\"]", rest)
        vals.append(q.group(1) if q else re.split(r"[;}]", rest, maxsplit=1)[0])
    return vals


def shadow_violation(val):
    """Harsh = a shadow layer with no blur radius or a zero blur radius."""
    v = val.strip()
    if not v or v.lower() in ("none", "inherit", "initial", "unset", "revert"):
        return False
    v = re.sub(r"(?:rgba?|hsla?|var|color-mix|calc)\([^)]*\)", " C ", v, flags=re.I)
    for seg in v.split(","):
        seg = re.sub(r"#[0-9A-Fa-f]{3,8}", " ", seg)
        seg = re.sub(r"\binset\b", " ", seg, flags=re.I)
        nums = re.findall(r"-?\d*\.?\d+(?:px|rem|em|vh|vw|%)?", seg)
        if not nums:
            continue
        if len(nums) < 3:  # offset-x offset-y but no blur -> harsh
            return True
        if re.fullmatch(r"-?0(?:\.0+)?(?:px|rem|em|vh|vw|%)?", nums[2]):  # blur 0
            return True
    return False


# --- nested border-radius (markup only) -------------------------------------
TAG_RE = re.compile(r"<(/?)([A-Za-z][\w.\-]*)((?:\"[^\"]*\"|'[^']*'|[^>'\"])*?)(/?)>")
VOID = {
    "img", "br", "hr", "input", "meta", "link", "source",
    "area", "base", "col", "embed", "track", "wbr",
}


def radius_of(attrs):
    m = re.search(r"class(?:Name)?\s*=\s*(?:\"([^\"]*)\"|'([^']*)')", attrs)
    if m:
        cls = m.group(1) or m.group(2) or ""
        rm = re.search(r"\brounded(?:-[A-Za-z0-9]+)*\b", cls)
        if rm:
            return ("tw", rm.group(0).lower())
    sm = re.search(r"style\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|\{\{([^}]*)\}\})", attrs)
    if sm:
        style = sm.group(1) or sm.group(2) or sm.group(3) or ""
        bm = re.search(r"border-?[Rr]adius\s*:\s*([^;,'\"}]+)", style)
        if bm:
            return ("css", re.sub(r"\s+", "", bm.group(1)).lower())
    return None


def nested_radius_findings(text):
    findings = []
    stack = []  # parent radius keys (None when a tag carries no radius)
    for m in TAG_RE.finditer(text):
        closing, name = m.group(1), m.group(2).lower()
        attrs, selfclose = m.group(3), m.group(4)
        if closing:
            if stack:
                stack.pop()
            continue
        rad = radius_of(attrs)
        if rad and stack and stack[-1] == rad:
            line_no = text.count("\n", 0, m.start()) + 1
            findings.append((line_no, "nested element shares its parent's border-radius (inner = outer - gap)"))
        if not (selfclose or name in VOID):
            stack.append(rad)
    return findings


def scan_text(path, text):
    findings = []
    ext = path.suffix.lower()
    for i, line in enumerate(text.splitlines(), 1):
        if EMOJI_RE.search(line):
            findings.append((i, "emoji used as a UI icon (use Lucide/Phosphor)"))
        if RE_BG.search(line):
            findings.append((i, "pure #000/#FFF background (use off-black/off-white)"))
        if RE_FONT.search(line):
            findings.append((i, "default font Inter/Roboto/Arial (pick a real display+body pairing)"))
        if RE_TRANS.search(line):
            findings.append((i, "transition: all (animate specific properties)"))
        if RE_SCALE.search(line):
            findings.append((i, "transform: scale(0) (scale to a visible floor, animate opacity)"))
        if RE_STOCK.search(line):
            findings.append((i, "stock/placeholder image (use real product screenshots)"))
        if RE_BORDERB.search(line):
            findings.append((i, "border-b used as a list divider (use whitespace/spacing)"))
        if ext in MARKUP_EXT and RE_HR.search(line):
            findings.append((i, "<hr> used as a divider (use whitespace/spacing)"))
        if any(shadow_violation(v) for v in find_shadow_values(line)):
            findings.append((i, "harsh shadow with no/zero blur (raise blur, lower opacity)"))
    if ext in MARKUP_EXT:
        findings.extend(nested_radius_findings(text))
    return findings


# --- target selection -------------------------------------------------------
def _skipped(p):
    return any(part in SKIP_DIRS for part in p.parts)


def git_modified():
    files = set()
    for cmd in (
        ["git", "diff", "--name-only", "--diff-filter=ACMR"],
        ["git", "diff", "--name-only", "--diff-filter=ACMR", "--cached"],
        ["git", "ls-files", "--others", "--exclude-standard"],
    ):
        try:
            out = subprocess.run(cmd, capture_output=True, text=True, timeout=30).stdout
        except Exception:
            continue
        for ln in out.splitlines():
            ln = ln.strip()
            if not ln:
                continue
            p = Path(ln)
            if p.suffix.lower() in FRONTEND_EXT and p.is_file() and not _skipped(p):
                files.add(p)
    return sorted(files)


def collect_targets(paths):
    if not paths:
        return git_modified()
    files = set()
    for raw in paths:
        p = Path(raw)
        if p.is_dir():
            for q in p.rglob("*"):
                if q.is_file() and q.suffix.lower() in FRONTEND_EXT and not _skipped(q):
                    files.add(q)
        elif p.is_file() and p.suffix.lower() in FRONTEND_EXT:
            files.add(p)
    return sorted(files)


def _rel(p):
    try:
        return p.resolve().relative_to(Path.cwd()).as_posix()
    except Exception:
        return p.as_posix()


def main():
    argv = sys.argv[1:]
    quiet = "--quiet" in argv
    targets = collect_targets([a for a in argv if not a.startswith("-")])

    findings = []
    for f in targets:
        try:
            text = f.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        for line_no, rule in scan_text(f, text):
            findings.append((_rel(f), line_no, rule))

    if not findings:
        if not quiet:
            n = len(targets)
            print(f"UI slop check: PASS ({n} frontend file{'' if n == 1 else 's'} scanned, no slop).")
        return 0

    seen = set()
    for rel, line_no, rule in findings:
        key = (rel, line_no, rule)
        if key in seen:
            continue
        seen.add(key)
        print(f"FAIL: UI Slop Detected - {rule}. {SEE}  ({rel}:{line_no})")
    print(f"\n{len(seen)} violation(s). Fix per references/ui-ux-design/PRO_UI_STANDARDS.md.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
