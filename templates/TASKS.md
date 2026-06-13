# Tasks — <feature>

Ordered, small, checkable steps. Each task should be the smallest safe change and independently verifiable. Implementation runs one task at a time, verifying each before the next.

## Acceptance criteria

- [ ] <what must be true when this feature is done>
- [ ] <observable behavior, not implementation detail>

## Tasks

- [ ] 1. <smallest first step> — files: `<path>` — verify: `<command>`
- [ ] 2. <next step> — files: `<path>` — verify: `<command>`
- [ ] 3. <next step> — files: `<path>` — verify: `<command>`

## Out of scope

- <explicitly not doing this now>

## Verification

```txt
python3 scripts/verify-changes.py
```

All tasks checked + verify passing = done. Otherwise status is NOT verified.
