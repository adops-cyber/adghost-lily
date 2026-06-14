#!/usr/bin/env python3
"""Check a Lily response against the enforced Lily Result Structure.

Read-only. Validates that a saved AI response follows the Lily Result Structure
(status line + plain body, audit, or owner/simple variant) and never claims
"done"/"verified" without real proof.

Usage:
    python scripts/check-execution-form.py <response.md>
    python scripts/check-execution-form.py -        # read from stdin

Output:
    Form: PASS / WEAK / FAIL
    Score: NN/100
    Missing: <blocks>
    Violations: <hard rule breaks>
    Fix: <single next fix>
Exit code 0 only when PASS.

Detection is format-agnostic: labels are matched as case-insensitive substrings
anywhere in the text, so markdown headings, bold labels, and plain "Label:" lines
all count. The body label phrases are distinctive enough to avoid false hits.
"""
import re
import sys

# Status line — exactly one should lead the response.
STATUS_LABELS = [
    ("DONE & VERIFIED", re.compile(r"done\s*&\s*verified", re.IGNORECASE)),
    ("DONE — NOT VERIFIED", re.compile(r"done\s*[—\-–]+\s*not\s+verified", re.IGNORECASE)),
    ("NEEDS YOUR APPROVAL", re.compile(r"needs?\s+your\s+approval", re.IGNORECASE)),
    ("BLOCKED — NEED INFO", re.compile(r"blocked\s*[—\-–]+\s*need\s+info", re.IGNORECASE)),
    ("ANSWER ONLY", re.compile(r"answer\s+only", re.IGNORECASE)),
]

# Standard body blocks (plain-English headings).
STANDARD = ["what i did", "what i looked at", "found", "sure", "proof", "risk", "next"]
# Audit / owner-short view shares these.
AUDIT = ["score", "verdict", "fix first", "don't touch"]

NOT_VERIFIED = re.compile(r"not\s+verified|no\s+check\s+ran|didn'?t\s+run|skipped", re.IGNORECASE)


def read_source():
    if len(sys.argv) < 2:
        print("Usage: check-execution-form.py <response.md|->")
        sys.exit(2)
    if sys.argv[1] == "-":
        return sys.stdin.read()
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            return f.read()
    except OSError as e:
        print(f"Cannot read input: {e}")
        sys.exit(2)


def detect_status(text):
    for name, rx in STATUS_LABELS:
        if rx.search(text):
            return name
    return None


def present(low, label):
    if label == "found":          # "What I found" or "What I changed"
        return "found" in low or "changed" in low
    return label in low


def main():
    text = read_source()
    low = text.lower()
    status = detect_status(text)

    use_audit = ("score" in low and "verdict" in low)
    body = AUDIT if use_audit else STANDARD
    required = ["status"] + body

    def have(label):
        return status is not None if label == "status" else present(low, label)

    hits = [b for b in required if have(b)]
    missing = [b for b in required if not have(b)]

    violations = []
    # Hard rule: "DONE & VERIFIED" must carry real proof and must not also say "not verified".
    if status == "DONE & VERIFIED":
        if not present(low, "proof") or NOT_VERIFIED.search(text):
            violations.append("Status is DONE & VERIFIED but no Proof block / says not verified")
    # Hard rule: a verified-success claim (tests pass / build pass / secure) without proof.
    if re.search(r"tests?\s+pass|build\s+pass|all\s+pass|\bsecure\b", low) \
            and not present(low, "proof") and not use_audit and status != "DONE — NOT VERIFIED":
        violations.append("Claims success without a Proof block")

    coverage = round(100 * len(hits) / len(required)) if required else 0
    score = max(0, coverage - 25 * len(violations))

    if score >= 85 and not violations:
        verdict = "PASS"
    elif score >= 60 and not violations:
        verdict = "WEAK"
    else:
        verdict = "FAIL"

    if violations:
        fix = "Add real Proof output or correct the status line, then re-check."
    elif missing:
        pretty = {"status": "Status line", "found": "What I found/changed"}
        fix = "Add the missing block(s): " + ", ".join(pretty.get(b, b) for b in missing) + "."
    else:
        fix = "Structure is complete. Keep it; append the memory line to .memory/hot-memory.md."

    print(f"Form variant: {'audit/owner' if use_audit else 'standard'}")
    print(f"Status line: {status or 'MISSING'}")
    print(f"Form: {verdict}")
    print(f"Score: {score}/100")
    print(f"Missing: {', '.join(missing) if missing else 'none'}")
    print(f"Violations: {', '.join(violations) if violations else 'none'}")
    print(f"Fix: {fix}")
    sys.exit(0 if verdict == "PASS" else 1)


if __name__ == "__main__":
    main()
