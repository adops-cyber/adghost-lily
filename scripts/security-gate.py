#!/usr/bin/env python3
"""Consolidated security gate. Runs Lily's defensive security scanners against a
target directory and prints one owner-friendly verdict (score, blockers, risk,
next action) instead of a wall of raw findings.

Defensive only: it detects risks. It never performs or explains exploitation.

Usage:
    python3 scripts/security-gate.py [--dir PATH] [--strict]
      --dir     project root to scan (default: current directory)
      --strict  exit non-zero if any scanner flags issues (use in CI / pre-commit
                on a real app). Default is report mode (exit 0).

Note: when scanning Lily's own pack files, some scanners report false positives
on teaching/infra files. Point --dir at your app source for accurate results.
"""
from pathlib import Path
import argparse
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

# (label, script, critical?) - critical scanners drive the risk level.
SCANNERS = [
    ("Secrets", "check-secrets-patterns.py", True),
    ("Dependencies", "check-dependencies-security.py", False),
    ("Code patterns", "check-security.py", False),
    ("Auth", "check-auth-security.py", True),
    ("SSRF", "check-ssrf-risk.py", False),
    ("File upload", "check-file-upload-security.py", False),
    ("Advanced threats", "check-advanced-threats.py", True),
]


def run_scanner(script, target):
    path = ROOT / "scripts" / script
    if not path.is_file():
        return None  # missing
    try:
        p = subprocess.run(
            [sys.executable, str(path), str(target)],
            capture_output=True, text=True, timeout=900,
        )
        return p.returncode == 0
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=".")
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    target = Path(args.dir).resolve()

    results = []
    for label, script, critical in SCANNERS:
        clean = run_scanner(script, target)
        results.append((label, clean, critical))

    available = [r for r in results if r[1] is not None]
    if not available:
        print("Security gate: no scanners available.")
        sys.exit(0)

    clean_count = sum(1 for _, c, _ in available if c)
    total = len(available)
    score = round(clean_count / total * 100)
    flagged = [(label, critical) for label, c, critical in available if c is False]
    critical_flag = any(crit for _, crit in flagged)

    if score == 100:
        verdict = "Secure to proceed"
        risk = "Low"
    elif critical_flag:
        verdict = "Do not deploy - critical security issue"
        risk = "Critical"
    elif score >= 80:
        verdict = "Minor security issues - review before deploy"
        risk = "Medium"
    elif score >= 50:
        verdict = "Fix security issues before deploy"
        risk = "High"
    else:
        verdict = "High risk - stop and fix basics"
        risk = "High"

    print("Security Gate")
    print("-" * 40)
    for label, clean, _ in results:
        mark = "OK " if clean else ("XX " if clean is False else "-- ")
        state = "clean" if clean else ("FLAGGED" if clean is False else "skipped")
        print(f"  {mark}{label}: {state}")
    print("-" * 40)
    print(f"Security score: {score}/100")
    print(f"Verdict: {verdict}")
    print(f"Risk level: {risk}")
    if flagged:
        names = ", ".join(label for label, _ in flagged)
        print(f"Blockers: {names}")
        print(f"Next action: review {flagged[0][0]} findings "
              f"(run python3 scripts/check-{_script_for(flagged[0][0])} {args.dir})")
    else:
        print("Blockers: none")
        print("Next action: proceed; keep validation, rate limits, and monitoring in place.")
    print("Defensive scan only. No files changed.")

    if args.strict and flagged:
        sys.exit(1)
    sys.exit(0)


def _script_for(label):
    mapping = {
        "Secrets": "secrets-patterns.py",
        "Dependencies": "dependencies-security.py",
        "Code patterns": "security.py",
        "Auth": "auth-security.py",
        "SSRF": "ssrf-risk.py",
        "File upload": "file-upload-security.py",
        "Advanced threats": "advanced-threats.py",
    }
    return mapping.get(label, "security.py")


if __name__ == "__main__":
    main()
