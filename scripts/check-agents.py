#!/usr/bin/env python3
"""Validate the Lily persona / subagent / orchestration registry.

Read-only. Ensures templates/lily-agents.json is internally consistent so the
host IDE can spawn subagents from it without surprises.

Checks:
- valid JSON, required top-level keys
- every subagent references an existing persona
- every subagent has the required fields and a valid mode
- every orchestration step references an existing subagent
- parallel fan-outs contain only read-only, parallel_safe subagents (no parallel writes)

Usage: python scripts/check-agents.py
Exit 0 = OK, 1 = problems.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "templates" / "lily-agents.json"

VALID_MODES = {
    "quick-answer", "read-only", "plan-only",
    "patch-proposal", "apply-after-approval", "auto-fix-safe",
}
REQUIRED_SUBAGENT_FIELDS = {"persona", "scope", "mode", "parallel_safe", "returns"}


def fail(msg, problems):
    problems.append(msg)


def main():
    problems = []
    if not REGISTRY.is_file():
        print(f"Missing registry: {REGISTRY.relative_to(ROOT).as_posix()}")
        return 1
    try:
        data = json.loads(REGISTRY.read_text(encoding="utf-8-sig"))
    except Exception as e:
        print(f"Invalid JSON: {e}")
        return 1

    personas = data.get("personas", {})
    subagents = data.get("subagents", {})
    orchestrations = data.get("orchestrations", {})

    if not personas:
        fail("No personas defined", problems)
    if not subagents:
        fail("No subagents defined", problems)

    for name, sa in subagents.items():
        missing = REQUIRED_SUBAGENT_FIELDS - set(sa)
        if missing:
            fail(f"subagent '{name}' missing fields: {', '.join(sorted(missing))}", problems)
            continue
        if sa["persona"] not in personas:
            fail(f"subagent '{name}' references unknown persona '{sa['persona']}'", problems)
        if sa["mode"] not in VALID_MODES:
            fail(f"subagent '{name}' has invalid mode '{sa['mode']}'", problems)
        if not isinstance(sa["parallel_safe"], bool):
            fail(f"subagent '{name}' parallel_safe must be true/false", problems)
        # A writing subagent must never be marked parallel-safe.
        if sa["parallel_safe"] and sa["mode"] in {"apply-after-approval", "auto-fix-safe", "patch-proposal"}:
            fail(f"subagent '{name}' is a writer but marked parallel_safe (unsafe)", problems)

    for oname, orch in orchestrations.items():
        members = list(orch.get("fan_out", [])) + list(orch.get("sequence", []))
        if not members:
            fail(f"orchestration '{oname}' has no fan_out/sequence", problems)
        for m in members:
            if m not in subagents:
                fail(f"orchestration '{oname}' references unknown subagent '{m}'", problems)
        # Parallel fan-outs must be read-only + parallel_safe.
        for m in orch.get("fan_out", []):
            sa = subagents.get(m, {})
            if not sa.get("parallel_safe") or sa.get("mode") != "read-only":
                fail(f"orchestration '{oname}' fan_out includes non-parallel/write subagent '{m}'", problems)

    print("Lily agents registry check")
    print("-" * 30)
    print(f"Personas: {len(personas)}  Subagents: {len(subagents)}  Orchestrations: {len(orchestrations)}")
    if problems:
        print(f"Status: FAIL ({len(problems)} problem(s))")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("Status: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
