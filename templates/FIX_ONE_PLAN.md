# Fix-One Plan

Fill this in for `/lily fix-one`. One issue only. Show files before editing. Get approval. Verify. Stop.

## Issue (one)

<the single issue being fixed>

## Why it is top priority

<one or two lines: risk and cost of ignoring>

## Files to change

```txt
<path>
<path>
```

No edits have been made yet. Approval required before changing files.

## Smallest safe change

<the minimal change, as a short description or minimal diff>

## Approval needed?

```txt
Yes if it touches: auth, database, migrations, deploy, secrets, payments,
package installs, or destructive commands.
Otherwise: low risk.
```

## Verification

```txt
<one command or test to confirm the fix>
```

## Result

<filled in after running verification: pass/fail + output>

## Rollback

<how to undo this change if verification fails>

## Handoff / Next issue

```txt
Changed: <what>
Verified: <how>
Next issue: <the next single thing, for a future /lily fix-one>
```
