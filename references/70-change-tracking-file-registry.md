<!-- Imported and integrated from uploaded v2.0 file: CHANGE_TRACKING.md. Use as scoped reference, not always-loaded context. -->

# 📝 Change Tracking & File Versioning System v2.0

<tldr>Track every file change via a registry, shadow index, and impact analysis so edits stay safe, reviewable, and reversible.</tldr>

## THE PROBLEM

```
User: "Change the auth system from JWT to session-based"
AI: "OK, I'll update the auth files"
    [AI modifies src/auth/jwt.ts → src/auth/session.ts]

Next session:
AI: "Let me check the auth implementation..."
    [AI opens src/auth/jwt.ts - THE OLD FILE]

AI: "I see you're using JWT. Let me add refresh tokens..."

User: "NO! I changed to session-based last time!"

Result: Wasted tokens, wrong code, user frustration, potential bugs
```

## THE SOLUTION: File Change Registry + Shadow Index

Every file change is tracked in a central registry. AI ALWAYS checks the registry before reading ANY file.

---

## Core Components

### 1. File Change Registry (`.memory/file-registry.json`)

**This is the SINGLE SOURCE OF TRUTH for all file states.**

```json
{
  "version": "2.0",
  "last_updated": "2026-06-12T17:06:00Z",
  "session_id": "sess-20260612-003",

  "files": {
    "src/auth/session.ts": {
      "status": "active",
      "created_at": "2026-06-12T16:30:00Z",
      "last_modified": "2026-06-12T16:45:00Z",
      "modified_by": "ai-session-003",
      "change_type": "created",
      "replaces": ["src/auth/jwt.ts"],
      "reason": "User requested session-based auth instead of JWT",
      "checksum": "a1b2c3d4",
      "lines": 145,
      "is_tested": true,
      "quality_gates_passed": true
    },

    "src/auth/jwt.ts": {
      "status": "deprecated",
      "created_at": "2026-06-12T14:00:00Z",
      "last_modified": "2026-06-12T16:30:00Z",
      "modified_by": "ai-session-003",
      "change_type": "deprecated",
      "replaced_by": "src/auth/session.ts",
      "reason": "Replaced by session-based auth per user request",
      "deprecation_date": "2026-06-12T16:30:00Z",
      "do_not_use": true
    },

    "src/components/UserProfile.tsx": {
      "status": "active",
      "created_at": "2026-06-12T15:00:00Z",
      "last_modified": "2026-06-12T16:50:00Z",
      "modified_by": "ai-session-003",
      "change_type": "modified",
      "changes": [
        {
          "timestamp": "2026-06-12T16:50:00Z",
          "description": "Added avatar upload feature",
          "lines_added": 45,
          "lines_removed": 12,
          "affected_functions": ["handleAvatarUpload", "renderAvatar"]
        }
      ],
      "checksum": "e5f6g7h8",
      "lines": 230,
      "is_tested": true,
      "quality_gates_passed": true
    }
  },

  "pending_changes": [
    {
      "file": "src/api/user.ts",
      "change_type": "planned",
      "reason": "Need to update API to support session auth",
      "depends_on": ["src/auth/session.ts"],
      "planned_by": "ai-session-003",
      "planned_at": "2026-06-12T16:55:00Z"
    }
  ],

  "deleted_files": [
    {
      "path": "src/auth/jwt-utils.ts",
      "deleted_at": "2026-06-12T16:30:00Z",
      "reason": "No longer needed with session auth",
      "replaced_by": null
    }
  ]
}
```

---

### 2. File Read Protocol (MANDATORY)

**BEFORE reading ANY file, the AI MUST:**

```
Step 1: Check .memory/file-registry.json
Step 2: Verify file status is "active"
Step 3: If status is "deprecated" → Read the replacement file instead
Step 4: If status is "deleted" → Do NOT read, inform user
Step 5: If file not in registry → Add it with status "active"
Step 6: After reading, verify checksum matches (detect external changes)
```

**Example AI Internal Monologue:**
```
User: "Add logout to the auth system"

AI thinks:
1. "I need to check auth implementation"
2. "Check file-registry for 'auth' files"
3. "Found: src/auth/jwt.ts → status: DEPRECATED, replaced_by: src/auth/session.ts"
4. "DO NOT read jwt.ts"
5. "Read src/auth/session.ts instead"
6. "Session auth confirmed. Adding logout..."
```

---

### 3. Change Log (`.memory/change-log.json`)

**Human-readable chronological log of all changes.**

```json
{
  "changes": [
    {
      "id": "chg-001",
      "timestamp": "2026-06-12T16:30:00Z",
      "session_id": "sess-003",
      "type": "architecture_change",
      "summary": "Switched auth from JWT to session-based",
      "requested_by": "user",
      "files_affected": [
        {
          "action": "created",
          "file": "src/auth/session.ts",
          "reason": "New session auth implementation"
        },
        {
          "action": "deprecated",
          "file": "src/auth/jwt.ts",
          "reason": "Replaced by session-based auth",
          "warning": "DO NOT USE - Read src/auth/session.ts instead"
        },
        {
          "action": "deleted",
          "file": "src/auth/jwt-utils.ts",
          "reason": "No longer needed"
        }
      ],
      "impact": {
        "breaking": true,
        "affected_modules": ["auth", "api", "middleware"],
        "requires_updates": ["src/api/user.ts", "src/middleware/auth.ts"]
      },
      "verification": {
        "tests_passed": true,
        "security_scan_passed": true,
        "user_approved": true
      }
    },
    {
      "id": "chg-002",
      "timestamp": "2026-06-12T16:50:00Z",
      "session_id": "sess-003",
      "type": "feature_addition",
      "summary": "Added avatar upload to user profile",
      "requested_by": "user",
      "files_affected": [
        {
          "action": "modified",
          "file": "src/components/UserProfile.tsx",
          "lines_changed": "+45, -12"
        },
        {
          "action": "created",
          "file": "src/components/AvatarUpload.tsx",
          "reason": "New avatar upload component"
        }
      ],
      "impact": {
        "breaking": false,
        "affected_modules": ["frontend"],
        "requires_updates": []
      }
    }
  ]
}
```

---

### 4. Shadow Index (`.memory/shadow-index.json`)

**Maps logical names to current physical files.**

```json
{
  "shadow_index": {
    "auth": {
      "current": "src/auth/session.ts",
      "history": [
        { "file": "src/auth/jwt.ts", "used_from": "2026-06-12T14:00:00Z", "used_until": "2026-06-12T16:30:00Z" }
      ]
    },
    "auth-middleware": {
      "current": "src/middleware/auth.ts",
      "history": []
    },
    "user-profile": {
      "current": "src/components/UserProfile.tsx",
      "history": []
    },
    "user-api": {
      "current": "src/api/user.ts",
      "history": []
    }
  }
}
```

**Usage:**
```
User: "Update the auth middleware"
AI: "Looking up 'auth-middleware' in shadow index..."
    → Current file: src/middleware/auth.ts
    → Read this file (verified active in registry)
    → Make changes
    → Update registry
```

---

## AI File Reading Rules (CRITICAL)

### Rule 1: ALWAYS Check Registry First
```
FORBIDDEN: Direct file read without registry check
   AI opens: src/auth/jwt.ts
   Result: Reads OLD, DEPRECATED file

REQUIRED: Registry-first reading
   AI checks: .memory/file-registry.json
   AI finds: jwt.ts is DEPRECATED, replaced_by: session.ts
   AI reads: src/auth/session.ts
   Result: Correct, current file
```

### Rule 2: Warn on Deprecated Files
```
If AI accidentally finds a deprecated file:
1. STOP reading
2. Check registry for replacement
3. Read replacement file
4. Warn user: "Note: I found an old version at X, using current version at Y"
```

### Rule 3: Detect External Changes
```
Before reading any file:
1. Check registry checksum
2. Calculate current file checksum
3. If mismatch → File was changed outside AI sessions
4. Update registry with new checksum
5. Log as "external_change"
```

### Rule 4: Track All Modifications
```
After modifying ANY file:
1. Update file entry in registry
2. Add entry to change-log
3. Update checksum
4. Update line count
5. Mark quality_gates status
6. Update shadow index if logical name changed
```

---

## Change Types

| Type | Description | Registry Action |
|------|-------------|-----------------|
| `created` | New file added | Add to registry as "active" |
| `modified` | Existing file changed | Update last_modified, add change entry |
| `deprecated` | File replaced but kept for reference | Mark "deprecated", link to replacement |
| `deleted` | File removed | Move to deleted_files, do not read |
| `renamed` | File moved/renamed | Update path, keep history |
| `planned` | Change scheduled but not done | Add to pending_changes |

---

## Impact Analysis System

**When a file changes, automatically identify what else needs updating:**

```json
{
  "impact_analysis": {
    "trigger": "src/auth/session.ts created (replaces jwt.ts)",
    "cascade": [
      {
        "file": "src/middleware/auth.ts",
        "reason": "Uses auth system - needs session support",
        "priority": "high",
        "status": "pending_update"
      },
      {
        "file": "src/api/user.ts",
        "reason": "API endpoints use auth - need session validation",
        "priority": "high",
        "status": "pending_update"
      },
      {
        "file": "src/components/LoginForm.tsx",
        "reason": "Login form submits to auth - may need session handling",
        "priority": "medium",
        "status": "pending_review"
      },
      {
        "file": "src/hooks/useAuth.ts",
        "reason": "Auth hook - may need session methods",
        "priority": "medium",
        "status": "pending_review"
      }
    ]
  }
}
```

**AI Behavior:**
```
After changing auth system:
1. Run impact analysis
2. List all affected files
3. Ask user: "These files may need updates due to auth change: [list]"
4. Update pending_changes in registry
5. Do NOT forget to update them in future sessions
```

---

## Session Handoff Protocol

**When a session ends, save this state:**

```json
{
  "session_handoff": {
    "session_id": "sess-003",
    "ended_at": "2026-06-12T17:00:00Z",
    "current_stage": 12,
    "active_task": "Implementing session-based auth",
    "files_in_progress": [
      {
        "file": "src/api/user.ts",
        "status": "needs_update",
        "reason": "Auth change impact - session validation needed",
        "blocking": false
      }
    ],
    "recent_changes": ["chg-001", "chg-002"],
    "warnings": [
      "src/auth/jwt.ts is DEPRECATED - use src/auth/session.ts",
      "3 files need updates due to auth system change"
    ],
    "next_session_recommendations": [
      "Update src/api/user.ts for session auth",
      "Update src/middleware/auth.ts for session validation",
      "Run full test suite after auth changes"
    ]
  }
}
```

**Next Session Startup:**
```
AI reads: .memory/session-handoff.json
AI reads: .memory/file-registry.json (all active files)
AI reads: .memory/change-log.json (last 5 changes)
AI reads: .memory/shadow-index.json

Result: AI knows:
- Current stage and task
- Which files are active vs deprecated
- What changes were made last session
- What files still need updates
- What warnings to heed
```

---

## File Registry Auto-Update Script

```bash
#!/bin/bash
# scripts/update-file-registry.sh
# Run this after ANY file change (manual or AI)

REGISTRY=".memory/file-registry.json"

# Calculate checksum for a file
calculate_checksum() {
  sha256sum "$1" | awk '{print $1}'
}

# Update registry entry
update_registry() {
  local file="$1"
  local action="$2"
  local reason="$3"
  local replaces="$4"

  # Check if file exists
  if [ ! -f "$file" ]; then
    echo "Warning: $file does not exist"
    return
  fi

  # Calculate new checksum
  checksum=$(calculate_checksum "$file")
  lines=$(wc -l < "$file")

  # Update JSON registry (using Node.js for JSON manipulation)
  node -e "
    const fs = require('fs');
    const registry = JSON.parse(fs.readFileSync('$REGISTRY', 'utf8'));

    if (!registry.files) registry.files = {};

    registry.files['$file'] = {
      status: 'active',
      last_modified: new Date().toISOString(),
      change_type: '$action',
      reason: '$reason',
      checksum: '$checksum',
      lines: $lines,
      is_tested: false,
      quality_gates_passed: false
    };

    if ('$replaces') {
      registry.files['$file'].replaces = ['$replaces'];
      if (registry.files['$replaces']) {
        registry.files['$replaces'].status = 'deprecated';
        registry.files['$replaces'].replaced_by = '$file';
        registry.files['$replaces'].do_not_use = true;
      }
    }

    registry.last_updated = new Date().toISOString();
    fs.writeFileSync('$REGISTRY', JSON.stringify(registry, null, 2));
    console.log('Updated registry for: $file');
  "
}

# Main
if [ $# -lt 2 ]; then
  echo "Usage: $0 <file> <action> [reason] [replaces]"
  echo "Actions: created, modified, deprecated, deleted"
  exit 1
fi

update_registry "$1" "$2" "${3:-}" "${4:-}"
```

---

## AI Agent Integration

### For Cursor (.cursor/rules/05-file-registry.mdc)

```markdown
---
description: File Registry & Change Tracking
glob: "**/*"
---

# File Registry Protocol

## Before Reading ANY File

1. Check `.memory/file-registry.json`
2. Verify file status:
   - `active` -> Read normally
   - `deprecated` -> Read `replaced_by` file instead
   - `deleted` -> Do NOT read, inform user
3. Verify checksum matches current file

## After Modifying ANY File

1. Run: `./scripts/update-file-registry.sh <file> modified "<reason>"`
2. Add entry to `.memory/change-log.json`
3. Run impact analysis on affected modules
4. Update `.memory/session-handoff.json`

## Forbidden Actions

- Reading files without registry check
- Ignoring deprecated status
- Forgetting to update registry after changes
- Not tracking breaking changes

## Required Actions

- Check registry before every file read
- Update registry after every file change
- Log all changes with reason
- Run impact analysis for architecture changes
- Save session handoff before ending
```

### For Claude Code (.claude/rules/05-file-registry.md)

```markdown
# File Registry & Change Tracking Rules

## CRITICAL: Always Check Registry First

Before reading any file in the project, you MUST:

1. Read `.memory/file-registry.json`
2. Look up the file you want to read
3. If status is "deprecated", read the `replaced_by` file instead
4. If status is "deleted", do not read it
5. If not in registry, add it after reading

## CRITICAL: Always Update Registry After Changes

After creating, modifying, or deleting any file:

1. Update `.memory/file-registry.json`
2. Add entry to `.memory/change-log.json`
3. If architecture change, run impact analysis
4. Update `.memory/session-handoff.json`

## Example Workflow

User: "Fix the auth bug"

Your process:
1. Read `.memory/file-registry.json`
2. Search for auth files
3. Find: `src/auth/jwt.ts` -> DEPRECATED, replaced_by: `src/auth/session.ts`
4. Read `src/auth/session.ts` (NOT jwt.ts)
5. Fix bug in session.ts
6. Update registry: session.ts modified
7. Add change log entry
8. Update session handoff
```

---

## User Commands

### "What changed last session?"
```
AI reads .memory/change-log.json
AI shows last 5 changes with summaries
```

### "Show me what files are deprecated"
```
AI reads .memory/file-registry.json
AI filters status="deprecated"
AI shows: "These files are deprecated, use these instead: [...]"
```

### "What still needs to be updated?"
```
AI reads .memory/file-registry.json pending_changes
AI reads impact analysis
AI shows: "These files need updates due to recent changes: [...]"
```

### "I changed X manually"
```
User: "I manually edited src/api/user.ts"
AI: "Let me update the registry to reflect your changes..."
AI runs update-file-registry.sh
AI verifies checksum matches
```

---

## Token Savings

| Scenario | Without Registry | With Registry | Savings |
|----------|-----------------|---------------|---------|
| Read wrong file, realize, read correct | 2K tokens | 100 tokens | 95% |
| Re-implement deprecated feature | 5K tokens | 0 tokens | 100% |
| Debug due to reading old code | 3K tokens | 0 tokens | 100% |
| Re-discover architecture changes | 2K tokens | 200 tokens | 90% |

---

## Summary

The Change Tracking System ensures:

1. AI never reads deprecated/old files
2. AI knows what the user changed
3. AI knows what still needs updating
4. Changes are logged with reasons
5. Impact analysis prevents missed updates
6. Session handoff preserves context
7. Token waste from wrong files is eliminated
8. Bugs from stale code are prevented

**This is not optional. It is a MANDATORY protocol for all file operations.**
