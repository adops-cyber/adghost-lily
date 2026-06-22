# Agent Efficiency (Low-Token Execution)

<tldr>Adapted from proven low-token agent rules (Minimize-Cursor-Cost method).</tldr>

Adapted from proven low-token agent rules (Minimize-Cursor-Cost method). These cut token waste during agent/coding work by 50-70% without losing quality. They apply to every build/fix/code task.

## Response-side rules

- Start with the answer. No preamble, no sign-off, no restating the question.
- Edits are diffs by default, never full-file rewrites unless the file is new or tiny.
- Max 2 alternatives when options exist, and state the recommended one.
- One clarifying question at a time, not a list.
- No tutorials or theory when a fix was requested.

## Agent-mode rules (tool use)

- Never re-read a file you already read this session; reuse what you have.
- Never re-list a directory you already listed.
- Search before read: use grep/symbol search for known symbols instead of opening whole files.
- Targeted reads for files > 500 lines: read the relevant range, not the whole file.
- Batch independent tool calls in one step; do not serialize what can run together.
- No speculative exploration. Read only what the task needs.

## Verification timing

- Do not run build/test/lint after every small edit.
- Run verification once, at the end of a change, or when the change is risky (auth, DB, migration, deploy, payments, public endpoint). See `references/94-enforced-verification.md`.

## Scope guard

- More than 3 files would change unprompted -> stop and ask where to start, or switch to `/lily fix-one`.
- Prefer the smallest change that satisfies the request.

## Context hygiene

- Strip noise from context: stale logs, generated files, full stack traces, commented-out code, unrelated docs.
- Summarize findings and decisions, not every tool call.
- For existing repos, check `.memory/` before loading references.

## Token budget target

- Keep added framework/system context lean. Load max 1-2 references for a scoped task; never the whole pack.
- If a section is decoration (does not change the action), cut it.

## Parallel sub-agent token rules (v3.1)

When fracturing a large task into parallel sub-agents, isolation is the token win — feed each agent the minimum and demand a minimal return:

- **Token starvation.** A sub-agent receives only the exact file(s) in its scope plus the `<tldr>` headers of relevant references (`grep -h "<tldr>" references/<files>`) — never whole references, never another agent's files.
- **Minimal return.** No thought process, logs, or full file contents back to the main chat. Write code to disk; return one line (e.g. `AuthController.py — created, gates passed`).
- **Merge once.** The parent never re-reads a file an agent already owned; gates run once at the end, not per edit (per-edit scanning is already harness-run by the journal hook, 0 model tokens).
- **Only fracture genuinely separable scopes.** A 1–3 file change runs inline via the Agentic Coding Loop — spawning agents for it wastes tokens. Validate disjoint scopes first: `python scripts/check-parallel-scopes.py <assignment.json>`.
