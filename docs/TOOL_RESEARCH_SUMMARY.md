# Tool Research Summary

This pack is designed around the common operating patterns of modern AI coding agents.

## Findings

- Repository instruction files are useful only when concise. Large context files can increase cost and reduce task success.
- Most tools support some form of persistent instructions, but the exact file differs.
- Scoped instructions are better than one huge always-on file.
- Natural-language rules are not enforcement. Critical rules need tests, scripts, CI, hooks, or permission controls.
- Autonomous terminal/browser access creates security risk if agents process untrusted repo files, markdown, webpages, or logs.
- Multi-agent tools need explicit roles and file ownership to prevent conflicting edits.

## Design Decisions

- Root files are routers, not manuals.
- Long checklists live in `references/`.
- Tool adapters live in their native paths.
- Security and verification gates are always present.
- The skill avoids exploit instructions and focuses on defensive review.
