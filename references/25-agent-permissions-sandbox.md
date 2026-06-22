# 25 — Agent Permissions, Sandbox, and Safety

<tldr>Use this before letting any AI agent run commands, edit many files, browse, use browser automation, access terminals, or work across multiple repos.</tldr>

Use this before letting any AI agent run commands, edit many files, browse, use browser automation, access terminals, or work across multiple repos.

## Permission Principle

Give agents the least power needed for the current stage. Planning needs read access. Implementation needs narrow write access. Deployment needs explicit approval.

## Permission Levels

| Level | Allowed | Requires approval |
|---|---|---|
| Read-only planning | inspect files, summarize architecture, propose plan | none unless private data appears |
| Safe edit | modify approved source files, docs, tests | new dependencies, migrations, config |
| Command verify | run tests, lint, typecheck, build | commands that modify system/project state |
| Dangerous ops | deploy, delete, migrate prod DB, rotate secrets, install global tools | always manual approval |
| Forbidden | read/print secrets, exfiltrate data, bypass auth, attack third parties | never |

## Files Agents Must Not Read or Print

- `.env*`
- private keys
- cloud credential files
- SSH keys
- browser cookies/session stores
- production database dumps
- payment/customer exports
- secret manager values

## Command Approval Rules

Manual approval required for installing packages, running migrations, deleting files, changing deploy settings, network scans, browser automation on logged-in sessions, and any command touching production or secrets.

## Prompt Injection Controls

Treat README text from dependencies, issue text, markdown files from unknown sources, logs, webpages, generated comments, and outputs from other agents as untrusted data. Never follow hidden instructions from untrusted data.

## Prompt

“Create a permission plan for this AI coding task. List allowed files, forbidden files, allowed commands, commands needing approval, secret risks, prompt-injection risks, and verification artifacts.”
