# Memory Prompts

## Initialize Memory

```txt
Initialize the project memory system. Create hot memory, session memory, and long-term memory files. Keep hot memory under 150 lines and do not store secrets.
```

## Save Session

```txt
Summarize this session into project memory. Include files changed, decisions made, errors fixed, tests run, blockers, and next tasks. Do not include secrets or temporary noise.
```

## Search Memory

```txt
Search project memory for prior decisions or bugs related to: [topic]. Return only relevant facts and mark whether each fact is current, stale, or uncertain.
```

## Prune Memory

```txt
Review project memory and remove stale, duplicated, or low-value items. Keep only durable facts that help future engineering work.
```
