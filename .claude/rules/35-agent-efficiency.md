# Agent Efficiency

Low-token execution rules for coding, editing, and tool use.

- Answer first. No preamble or sign-off. Edits are diffs, not full-file rewrites.
- Never re-read a file or re-list a directory already seen this session.
- Search before read (grep known symbols). For files > 500 lines, read only the needed range.
- Batch independent tool calls; no speculative exploration.
- Do not build/test/lint after every edit; verify once at the end or on risky changes.
- More than 3 files would change unprompted -> stop and ask, or use `/lily fix-one`.
- Max 2 options with a recommendation; one question at a time.
- Deep rules: `references/92-agent-efficiency.md`.
