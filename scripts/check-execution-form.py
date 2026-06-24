#!/usr/bin/env python3
"""Check a Lily response against the enforced Lily Result Structure.

Read-only. Validates that a saved AI response follows the Lily Result Structure
(status line + plain body, audit, or owner/simple variant) and never claims
"done"/"verified" without real proof.

Usage:
    python scripts/check-execution-form.py <response.md>
    python scripts/check-execution-form.py -        # read from stdin
    python scripts/check-execution-form.py --variant=bug <response.md>

Specialized Result Variants (references/102-enhanced-result-structures.md):
    --variant=bug       FAIL if the "Root Cause" header is missing.
    --variant=refactor  FAIL if "Before" or "After" is missing.
    --variant=plan      FAIL if "Data Flow" is missing.
    --variant=audit     FAIL if "Score"/"Verdict" are missing (shares audit checks).
Without --variant, grading uses the lean Output Law: Status + Summary & Changes
+ Next; Proof only when the status claims verification; Risk & Rollback only for
dangerous-surface changes (DB/auth/migration/deploy/payments/install).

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

# Standard body blocks (v3.4 lean form): Summary & Changes + Next are always
# required. Proof is required only when the status claims verification (hard rule
# below); Risk & Rollback only for dangerous-surface changes (hard rule below).
STANDARD = ["summary", "next"]
# Audit / owner-short view shares these.
AUDIT = ["score", "verdict", "fix first", "don't touch"]

# "Summary & Changes" — also accept the legacy "What I did/found/changed" phrasing.
SUMMARY_RE = re.compile(r"summary|\bchanges\b|what i did|what i (found|changed)", re.IGNORECASE)
# Risk & Rollback / Risk & undo block.
RISK_RE = re.compile(r"risk\s*&\s*(rollback|undo)|\brollback\b", re.IGNORECASE)
# Dangerous surfaces that REQUIRE a Risk & Rollback block when changed.
DANGER_RE = re.compile(
    r"\b(migration|migrations|alter\s+table|drop\s+(table|column)|schema\s+(change|migration)|"
    r"backfill|deploy(ment|ed|ing)?|payment|stripe|billing|"
    r"jwt|oauth|rbac|session\s+token|password\s+hash|auth\s+(middleware|flow|guard)|"
    r"npm\s+install|pnpm\s+add|yarn\s+add|pip\s+install|"
    r"install(ed|ing)?\s+(the\s+)?(new\s+)?(package|dependency|dependencies)|new\s+dependency)\b",
    re.IGNORECASE,
)

NOT_VERIFIED = re.compile(r"not\s+verified|no\s+check\s+ran|didn'?t\s+run|skipped", re.IGNORECASE)


FLAGS = {"--require-intake"}
VARIANT_RE = re.compile(r"^--variant=(\w+)$")

# Specialized Result Variant -> required headers (matched as substrings, like the
# body labels). audit reuses the Score/Verdict path already in main().
VARIANT_REQ = {
    "bug": [("Root Cause", re.compile(r"root\s+cause", re.IGNORECASE))],
    "refactor": [("Before", re.compile(r"\bbefore\b", re.IGNORECASE)),
                 ("After", re.compile(r"\bafter\b", re.IGNORECASE))],
    "plan": [("Data Flow", re.compile(r"data\s+flow", re.IGNORECASE))],
    "audit": [("Score", re.compile(r"\bscore\b", re.IGNORECASE)),
              ("Verdict", re.compile(r"\bverdict\b", re.IGNORECASE))],
}


def parse_variant():
    for a in sys.argv[1:]:
        m = VARIANT_RE.match(a)
        if m:
            return m.group(1).lower()
    return None

# A reply is a feature/PRP build when it carries the PRP contract shape or an
# explicit PRP path. Conservative on purpose: ordinary bug/answer replies don't
# match, so flag-free grading (and the golden tests) stay green.
INTAKE_RE = re.compile(r"\[\s*intake\s*\]", re.IGNORECASE)
FEATURE_BUILD_RE = re.compile(
    r"implementation plan", re.IGNORECASE)
FEATURE_FILES_RE = re.compile(r"files to (change|inspect)", re.IGNORECASE)
PRP_PATH_RE = re.compile(r"path:\s*prp", re.IGNORECASE)


def read_source():
    args = [a for a in sys.argv[1:] if a not in FLAGS and not VARIANT_RE.match(a)]
    if not args:
        print("Usage: check-execution-form.py [--require-intake] <response.md|->")
        sys.exit(2)
    src = args[0]
    if src == "-":
        return sys.stdin.read()
    try:
        with open(src, encoding="utf-8") as f:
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
    if label == "summary":        # "Summary & Changes" or legacy "What I did/found/changed"
        return bool(SUMMARY_RE.search(low))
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
    # Hard rule: legacy ##-header form without status line.
    if re.search(r"^#{1,4}\s*(Mode|Verification|Verified|Overall health)\b", text, re.MULTILINE | re.IGNORECASE):
        if status is None:
            violations.append("Uses legacy ## headers without a status line — use Output Law")
    # Hard rule: "DONE & VERIFIED" must carry real proof and must not also say "not verified".
    if status == "DONE & VERIFIED":
        if not present(low, "proof") or NOT_VERIFIED.search(text):
            violations.append("Status is DONE & VERIFIED but no Proof block / says not verified")
    # Hard rule: a verified-success claim (tests pass / build pass / secure) without proof.
    if re.search(r"tests?\s+pass|build\s+pass|all\s+pass|\bsecure\b", low) \
            and not present(low, "proof") and not use_audit and status != "DONE — NOT VERIFIED":
        violations.append("Claims success without a Proof block")
    # Hard rule (v3.2): a complex feature/PRP build must carry the [INTAKE] block.
    # Forced with --require-intake, or auto-detected from the PRP contract shape.
    require_intake = "--require-intake" in sys.argv
    is_feature_build = bool(PRP_PATH_RE.search(text)) or (
        bool(FEATURE_BUILD_RE.search(text)) and bool(FEATURE_FILES_RE.search(text)))
    if (require_intake or is_feature_build) and not INTAKE_RE.search(text):
        violations.append("Missing Sequential Intake")
    # Hard rule (v3.3): a Specialized Result Variant must carry its key headers.
    variant = parse_variant()
    if variant in VARIANT_REQ:
        missing_v = [name for name, rx in VARIANT_REQ[variant] if not rx.search(text)]
        if missing_v:
            violations.append(f"{variant} variant missing: {', '.join(missing_v)}")
    # Hard rule (v3.4): a change touching a dangerous surface must carry Risk & Rollback.
    # Conversely a UI tweak / standard bug fix must NOT be failed for omitting it.
    changed = status in ("DONE & VERIFIED", "DONE — NOT VERIFIED", "NEEDS YOUR APPROVAL")
    if changed and not use_audit and DANGER_RE.search(text) and not RISK_RE.search(text):
        violations.append("Dangerous surface (DB/auth/migration/deploy/payments/install) but no Risk & Rollback block")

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
        pretty = {"status": "Status line", "summary": "Summary & Changes"}
        fix = "Add the missing block(s): " + ", ".join(pretty.get(b, b) for b in missing) + "."
    else:
        fix = "Structure is complete. Keep it; append the memory line to .memory/hot-memory.md."

    print(f"Form variant: {variant or ('audit/owner' if use_audit else 'standard')}")
    print(f"Status line: {status or 'MISSING'}")
    print(f"Form: {verdict}")
    print(f"Score: {score}/100")
    print(f"Missing: {', '.join(missing) if missing else 'none'}")
    print(f"Violations: {', '.join(violations) if violations else 'none'}")
    print(f"Fix: {fix}")
    sys.exit(0 if verdict == "PASS" else 1)


if __name__ == "__main__":
    main()
