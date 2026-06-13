# Install AdGhost Lily

## In a new repo

Copy the Lily package into the repo, then run:

```bash
bash scripts/setup-project.sh
```

## In an existing repo

Recommended first:

```bash
bash scripts/generate-repo-map.sh . REPO_MAP.md
bash scripts/ai-session-startup.sh || true
```

Then ask your AI builder:

```txt
/lily audit repo
Mode: read-only. Use REPO_MAP.md and do not modify files.
```

## For AI builders

- Claude Code: read `CLAUDE.md` and `.claude/rules/`.
- Cursor: read `.cursor/rules/`.
- Codex/AGENTS tools: read `AGENTS.md`.
- GitHub Copilot: read `.github/copilot-instructions.md` and `.github/instructions/`.
- Other tools: use `/lily` prompts as plain text.
