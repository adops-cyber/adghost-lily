# Memory Schema Guide

<tldr>txt</tldr>

## Directory Structure

```txt
.skill/memory/
├── CLAUDE.md
├── config.json
├── sessions/
│   ├── current.json
│   └── archive/
├── knowledge/
│   ├── project.json
│   ├── architecture.json
│   ├── patterns.json
│   ├── bugs.json
│   ├── dependencies.json
│   └── facts.jsonl
└── snapshots/
```

## project.json

Tracks project state.

```json
{
  "version": "1.6.0",
  "project": {
    "name": "[PROJECT_NAME]",
    "description": "[PROJECT_DESCRIPTION]",
    "stage": 1,
    "stage_name": "Idea Discussion",
    "stage_progress": 0,
    "tech_stack": {
      "frontend": "[TO BE DEFINED]",
      "backend": "[TO BE DEFINED]",
      "database": "[TO BE DEFINED]",
      "auth": "[TO BE DEFINED]",
      "hosting": "[TO BE DEFINED]"
    }
  },
  "milestones": [],
  "active_tasks": [],
  "recent_decisions": []
}
```

## architecture.json

Tracks architecture decisions and system shape.

```json
{
  "system_context": {
    "users": [],
    "external_systems": [],
    "deployment": "[TO BE DEFINED]"
  },
  "containers": [],
  "data_stores": [],
  "key_flows": [],
  "adrs": []
}
```

## patterns.json

Tracks conventions and reusable patterns.

```json
{
  "coding_conventions": {
    "naming": {},
    "structure": {},
    "error_handling": ""
  },
  "patterns": []
}
```

## bugs.json

Tracks resolved bugs and active investigations.

```json
{
  "resolved_bugs": [],
  "active_investigations": []
}
```

## sessions/current.json

Tracks current working session.

```json
{
  "started_at": "",
  "last_activity": "",
  "agent": "",
  "stage": 1,
  "active_task": "",
  "files_touched": [],
  "commands_run": [],
  "errors_encountered": [],
  "decisions_made": [],
  "commits_made": [],
  "next_tasks": [],
  "summary": ""
}
```

## facts.jsonl

Optional append-only fact log. Each line should be one JSON object.

## Confidence Policy

- `0.9-1.0`: verified from repo, docs, tests, or user approval
- `0.7-0.89`: likely but should be checked before critical work
- `<0.7`: do not promote to hot memory

## Staleness Policy

Any fact older than 90 days should be checked before use if it involves dependency versions, API behavior, cloud pricing, deployment settings, security rules, or compliance constraints.
