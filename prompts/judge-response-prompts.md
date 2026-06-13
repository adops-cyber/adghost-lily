# Judge Response Prompts

Use these as plain text in any AI builder. They let you grade an AI answer using the Response Quality Scorecard, so you can tell if the AI behaved well without being technical.

## Judge any response

```txt
/lily judge-response
Score the response I paste using templates/RESPONSE_QUALITY_SCORECARD.md.
Check: followed command, no unapproved file changes, gave score/risk/next action,
reasonable token use, no unnecessary references, no test claims without proof,
not too technical. Output only: Response quality, Reason, Next. Do not change files.

--- response to judge ---
<paste the AI response here>
```

## Quick verdict only

```txt
/lily judge-response --simple
Give only: Response quality (Good/OK/Bad) and one next instruction.

--- response to judge ---
<paste the AI response here>
```

## Redo request (when verdict is Bad)

```txt
The last response scored Bad. Redo it in owner mode:
score /100, verdict, top 5 issues, risk level, next best action, fix now yes/no.
No deep theory. Do not change files.
```
