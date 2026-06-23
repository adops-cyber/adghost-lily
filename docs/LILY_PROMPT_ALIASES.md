# Lily Prompt Aliases — Built by AdGhost

Lily is the AI software-building skill, built by AdGhost. Use the short name in prompts to reduce token waste.

## Preferred names

| Use case | Name | Example prompt |
|---|---|---|
| Primary brand | Lily | Use Lily for this project. |
| Ultra-short alias | AL | AL: continue from memory and show the next stage. |
| Developer credit | Built by AdGhost | — |
| Legacy alias | AdGhost Lily | (still recognized; prefer Lily) |
| Package / folder id | adghost-lily | Install the `adghost-lily` skill. |

## Recommended prompts

```txt
Use Lily. Identify the current stage, load only the relevant reference docs, and guide me step by step.
```

```txt
AL: continue from the latest session handoff. Search memory only if needed. Do not load all docs.
```

```txt
Use Lily to create the PRD. Reference the PRD docs and list unknowns before making assumptions.
```

```txt
Use Lily to debug this bug. Search memory, check the doc reference map, identify the affected layer, propose the smallest fix, and give verification commands.
```

## Naming rule for future releases

Do not reintroduce the old long public name in prompts. Keep the long phrase only as historical context if needed.
