# 04 — User Flow, App Flow, and System Flow

<tldr>Make the workflow understandable before screens and code.</tldr>

## Goal

Make the workflow understandable before screens and code.

## User Flow

- Entry point
- First action
- Decision points
- Success path
- Error path
- Empty states
- Notifications
- Return/retention path

## Admin Flow

- Login
- Review data
- Approve/reject/change status
- Manage users
- Audit actions
- Resolve errors

## System Flow

- Request enters frontend
- Backend validates input
- Backend checks auth and authorization
- Backend runs business logic
- Database changes
- External API calls
- Worker/queue if needed
- Logs/metrics emitted
- Response returned

## Prompt

```md
Create detailed user, admin, and system flows for this project.
Include every step, decision point, backend action, database change, external integration, error state, notification, and audit log.
```
