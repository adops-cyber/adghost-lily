# 10 — Database Design Checklist

<tldr>Design the database around real workflows, not random screens.</tldr>

## Goal

Design the database around real workflows, not random screens.

## Checks

- Tables map to real entities.
- Relationships are explicit.
- Foreign keys exist where needed.
- Indexes match queries.
- Unique constraints prevent duplicates.
- Status fields have clear allowed values.
- Soft delete is used only when needed.
- Audit logs exist for important changes.
- Migrations are versioned.
- Backups and restore tests are planned.
- Row-level security or access policies exist when applicable.

## Common Mistakes

- Creating tables before workflows are clear.
- Using JSON columns for everything.
- Missing indexes on foreign keys and filters.
- Confusing user status, payment status, processing status, and approval status.
- No audit trail for admin actions.

## Prompt

```md
Design the database schema for this project.
Include tables, columns, relationships, constraints, indexes, status enums, audit logs, access rules, migration plan, and backup plan.
Also tell me which tables are unnecessary or duplicated.
```
