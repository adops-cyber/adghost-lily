# 54 — User Flow, Screen Flow, API Flow, Error Flow, State Machine

<tldr>Flows prevent vague builds. They map the user journey, screens, backend actions, database changes, errors, and notifications before implementation starts.</tldr>

## Purpose

Flows prevent vague builds. They map the user journey, screens, backend actions, database changes, errors, and notifications before implementation starts.

## Required Flow Types

### 1. User Flow

```md
[Entry point] → [First action] → [Decision] → [Success path] → [Final outcome]
```

Include:
- Entry points
- Primary success path
- Decision points
- Empty states
- Error paths
- Return/retention path

### 2. Screen Flow

For each screen:

```md
Screen: [Name]
URL/Route:
Entry points:
Exit points:
Primary CTA:
Secondary actions:

Elements:
| Element | Type | Validation | Empty State | Error State | Loading State |

Actions:
| Action | Trigger | API Call | Success | Error | Audit Log |
```

### 3. API/System Sequence Flow

For each critical action:

```md
User → Frontend → API → Auth check → Business logic → DB → External service/queue → Response → Notification/log
```

Include:
- Request payload
- Auth/authorization checks
- Validation
- DB mutations
- External calls
- Worker/queue steps
- Logs and metrics
- Response format

### 4. Error Flow

```md
| Error | Trigger | User Message | System Action | HTTP Code | Log Level | Alert? |
```

### 5. State Machine

For key entities:

```md
[draft] → [submitted] → [approved] → [active]
[draft] → [cancelled]
[active] → [suspended]
```

Include rules:
- Which states are editable?
- Which states are terminal?
- Which transitions require admin?
- Which transitions trigger notifications?

### 6. Notification Flow

```md
| Trigger | Channel | Recipient | Template | Timing | Retry Policy |
```

## Quality Gate: Flows → UI/API/DB

Do not proceed unless:

- Every must-have user story has a flow.
- Every critical action has an API/system flow.
- Errors are mapped before coding.
- State machines exist for status-heavy entities.
- Notifications and audit logs are explicit.

## Prompt

```md
Create complete user, screen, API/system, error, state-machine, and notification flows for this project.
Project context: [paste]
Must-have user stories: [paste]

For every important action, include frontend step, backend validation, auth/authorization check, DB change, external integration, worker/queue, error state, audit log, and notification.
```
