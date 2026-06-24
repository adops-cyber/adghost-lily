#!/usr/bin/env python3
"""check-tldr.py - enforce a <tldr> block at the top of every reference file.

v3.0 token layer. Every file in references/ (top level) plus the four main
references/ui-ux-design/*.md design files must start (right after its H1) with a
<tldr>...</tldr> block of <= 3 lines holding the core rule. In low-budget mode
the agent reads only these blocks instead of whole files.

Usage:
  python scripts/check-tldr.py            # lint: exit 1 if any file lacks a valid <tldr>
  python scripts/check-tldr.py --fix      # insert a grounded <tldr> (derived from the
                                          # file's own opening line) where missing

The inserted tldr is extracted from the file's existing content (first real
sentence), never invented, so it can't hallucinate a rule the file doesn't state.
"""
import sys
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF_DIR = ROOT / "references"
UIUX = REF_DIR / "ui-ux-design"

MAX_TLDR_LINES = 3
MAX_TLDR_CHARS = 200


def target_files():
    files = sorted(p for p in REF_DIR.glob("*.md"))
    for name in ("UNIFIED_DESIGN_SYSTEM.md", "COMPONENT_SYSTEM.md", "3D_MOTION_SYSTEM.md", "PRO_UI_STANDARDS.md"):
        p = UIUX / name
        if p.exists():
            files.append(p)
    return files


def has_tldr(text):
    head = "\n".join(text.splitlines()[:8])
    return "<tldr>" in head.lower()


def valid_tldr(text):
    m = re.search(r"<tldr>(.*?)</tldr>", text, re.IGNORECASE | re.DOTALL)
    if not m:
        return False
    body = m.group(1).strip()
    if not body:
        return False
    if body.count("\n") + 1 > MAX_TLDR_LINES:
        return False
    return True


def is_content_line(line):
    s = line.strip()
    if not s:
        return False
    if s.startswith("#") or s.startswith("|") or s.startswith(">"):
        return False
    if set(s) <= set("-=*_ "):  # separators / rules
        return False
    return True


def extract_seed(lines):
    """First real sentence of the first content line after the H1."""
    started = False
    for line in lines:
        if not started:
            if line.lstrip().startswith("# "):
                started = True
            continue
        if is_content_line(line):
            seed = line.strip()
            seed = re.sub(r"[*_`]", "", seed)            # drop md emphasis
            seed = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", seed)  # links -> text
            # first sentence, capped
            parts = re.split(r"(?<=[.!?])\s+", seed)
            out = parts[0].strip()
            if len(out) < 30 and len(parts) > 1:
                out = (out + " " + parts[1]).strip()
            if len(out) > MAX_TLDR_CHARS:
                out = out[:MAX_TLDR_CHARS].rsplit(" ", 1)[0] + "..."
            return out
    return None


def insert_tldr(text):
    lines = text.splitlines()
    h1_idx = next((i for i, l in enumerate(lines) if l.lstrip().startswith("# ")), None)
    seed = extract_seed(lines)
    if not seed:  # None or empty after stripping -> leave for a hand-written tldr
        return None
    block = ["", f"<tldr>{seed}</tldr>"]
    if h1_idx is None:
        new = block[1:] + [""] + lines
    else:
        new = lines[: h1_idx + 1] + block + lines[h1_idx + 1:]
    return "\n".join(new) + ("\n" if text.endswith("\n") else "")


def main():
    fix = "--fix" in sys.argv
    missing, fixed, ok = [], [], 0
    for p in target_files():
        text = p.read_text(encoding="utf-8")
        if has_tldr(text) and valid_tldr(text):
            ok += 1
            continue
        if fix and not has_tldr(text):
            new = insert_tldr(text)
            if new:
                p.write_text(new, encoding="utf-8", newline="\n")
                fixed.append(p.name)
                continue
        missing.append(p.name)

    if fix:
        print(f"tldr: {ok} already valid, {len(fixed)} inserted, {len(missing)} could not fix")
        for n in fixed:
            print(f"  + {n}")
        for n in missing:
            print(f"  ! {n} (no seed / invalid existing block)")
        return 1 if missing else 0

    total = ok + len(missing)
    print(f"tldr lint: {ok}/{total} reference files have a valid <tldr>")
    for n in missing:
        print(f"  MISSING/INVALID: {n}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
