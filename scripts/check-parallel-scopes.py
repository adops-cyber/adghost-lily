#!/usr/bin/env python3
"""check-parallel-scopes.py - enforce disjoint file scopes for Parallel
Orchestration Mode (v3.1).

The hard rule: when Lily fractures a task across parallel sub-agents, no two
agents may be assigned the same file. This script makes that rule executable
instead of a promise - run it on the proposed assignment BEFORE spawning.

Input (JSON), either shape:
    {"agent-a": ["api/auth.py"], "agent-b": ["web/login.tsx"]}
    [{"agent": "a", "files": ["api/auth.py"]}, {"agent": "b", "files": [...]}]

Usage:
    python scripts/check-parallel-scopes.py <assignment.json>   # or '-' for stdin
    python scripts/check-parallel-scopes.py --selftest          # built-in cases

Exit 0 = scopes are disjoint (safe to spawn). Exit 1 = overlap (do not spawn).
Path comparison is case-insensitive so Windows file collisions are caught too.
"""
import json
import sys
from collections import defaultdict


def _norm(p):
    return str(p).replace("\\", "/").strip().lstrip("./").casefold()


def parse_assignment(data):
    """Return {agent: [original_files]} from either supported shape."""
    out = {}
    if isinstance(data, dict):
        for agent, files in data.items():
            out[str(agent)] = list(files or [])
    elif isinstance(data, list):
        for item in data:
            if isinstance(item, dict):
                agent = str(item.get("agent") or item.get("name") or f"agent-{len(out)}")
                out[agent] = list(item.get("files") or item.get("scope") or [])
    return out


def find_overlaps(assignment):
    """Map normalized-file -> sorted list of agents that share it (len > 1)."""
    owners = defaultdict(set)
    originals = {}
    for agent, files in assignment.items():
        for f in files:
            key = _norm(f)
            if not key:
                continue
            owners[key].add(agent)
            originals.setdefault(key, f)
    return {originals[k]: sorted(v) for k, v in owners.items() if len(v) > 1}


def evaluate(assignment):
    agents = len(assignment)
    files = sum(len(v) for v in assignment.values())
    overlaps = find_overlaps(assignment)
    return agents, files, overlaps


def report(assignment):
    agents, files, overlaps = evaluate(assignment)
    print(f"Parallel scopes: {agents} agents, {files} file assignments")
    if overlaps:
        print("Disjoint: NO")
        print(f"Overlaps: {len(overlaps)} file(s) assigned to >1 agent")
        for f, who in sorted(overlaps.items()):
            print(f"  {f}  <-  {', '.join(who)}")
        print("Next action: give each shared file to exactly one agent, or do it serially.")
        return 1
    print("Disjoint: YES")
    print("Next action: safe to spawn - each agent owns an isolated file set.")
    return 0


def selftest():
    disjoint = {"a": ["api/auth.py"], "b": ["web/login.tsx"]}
    overlap = {"a": ["api/auth.py", "shared/util.py"], "b": ["shared/Util.py"]}
    ok = evaluate(disjoint)[2] == {}
    bad = bool(evaluate(overlap)[2])  # case-insensitive: util.py == Util.py
    print(f"selftest disjoint-case clean: {ok}")
    print(f"selftest overlap-case caught (incl. case-only collision): {bad}")
    return 0 if (ok and bad) else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    if len(sys.argv) < 2:
        print("Usage: check-parallel-scopes.py <assignment.json|-> | --selftest")
        return 2
    src = sys.argv[1]
    try:
        raw = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
        data = json.loads(raw)
    except Exception as e:
        print(f"Cannot read/parse assignment: {e}")
        return 2
    assignment = parse_assignment(data)
    if not assignment:
        print("No agent->files assignment found in input.")
        return 2
    return report(assignment)


if __name__ == "__main__":
    sys.exit(main())
