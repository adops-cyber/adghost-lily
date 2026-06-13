# Token Strategy

## Rule

Do not make the agent read everything. Make it read the right thing.

## Strategy

1. Root agent file: short mission, gates, router.
2. Scoped rules: only relevant to file type/task.
3. References: loaded on demand.
4. Templates: used only when producing artifacts.
5. Scripts/tests: enforce rules without spending tokens.

## Success Metrics

- Root instructions stay under 8 KB.
- Agent answers identify current stage.
- Agent does not produce unrelated lifecycle stages.
- Agent verifies changes instead of claiming success.
- User can continue with one next prompt.
