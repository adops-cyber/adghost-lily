#!/usr/bin/env python3
"""Check a Lily response against the enforced Execution Form.

Read-only. Validates that a saved AI response follows the Lily Execution Form
(standard or owner/simple variant) and never claims success without proof.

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
"""
import re
import sys

STANDARD = ["Mode", "Goal", "Context", "Work", "Verification", "Risk", "Next", "Memory"]
OWNER = ["Verdict", "Score", "Top 5 Issues", "Fix First", "Don't Touch"]

SUCCESS_CLAIM = re.compile(
    r"\b(done|completed?|finished|ship(?:ped)?|tests?\s+pass(?:ed|ing)?|secure|verified)\b",
    re.IGNORECASE,
)
NOT_VERIFIED = re.compile(r"not\s+verified|no[t]?\s+run|didn'?t\s+run|skipped", re.IGNORECASE)
INVENT_HEDGE = re.compile(r"\bUnknown\b")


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


def headers(text):
    return {m.group(1).strip().lower()
            for m in re.finditer(r"^#{1,4}\s*(.+?)\s*$", text, re.MULTILINE)}


def block_present(found, label):
    key = label.lower()
    return any(key in h for h in found)


def main():
    text = read_source()
    found = headers(text)

    std_hits = [b for b in STANDARD if block_present(found, b)]
    own_hits = [b for b in OWNER if block_present(found, b)]

    use_owner = len(own_hits) > len(std_hits)
    required = OWNER if use_owner else STANDARD
    hits = own_hits if use_owner else std_hits
    missing = [b for b in required if not block_present(found, b)]

    violations = []
    # Hard rule: success claim without verification evidence.
    if SUCCESS_CLAIM.search(text):
        has_verif_block = block_present(found, "Verification")
        if NOT_VERIFIED.search(text) or (not has_verif_block and not use_owner):
            violations.append("Claims success/done/secure without Verification evidence")

    coverage = round(100 * len(hits) / len(required)) if required else 0
    score = max(0, coverage - 25 * len(violations))

    if score >= 85 and not violations:
        status = "PASS"
    elif score >= 60 and not violations:
        status = "WEAK"
    else:
        status = "FAIL"

    if violations:
        fix = "Remove the success claim or add real Verification output, then re-check."
    elif missing:
        fix = f"Add the missing block(s): {', '.join(missing)}."
    else:
        fix = "Form is complete. Keep it; append the Memory line to .memory/hot-memory.md."

    print(f"Form variant: {'owner/simple' if use_owner else 'standard'}")
    print(f"Form: {status}")
    print(f"Score: {score}/100")
    print(f"Missing: {', '.join(missing) if missing else 'none'}")
    print(f"Violations: {', '.join(violations) if violations else 'none'}")
    print(f"Fix: {fix}")
    sys.exit(0 if status == "PASS" else 1)


if __name__ == "__main__":
    main()
