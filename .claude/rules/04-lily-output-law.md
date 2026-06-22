# Lily Output Law

Every non-trivial reply **starts with exactly one status line** (no preamble):

`DONE & VERIFIED` | `DONE — NOT VERIFIED` | `NEEDS YOUR APPROVAL` | `BLOCKED — NEED INFO` | `ANSWER ONLY`

Then plain body: **What I did** · **What I looked at** · **What I found/changed** · **Sure / Guessing / Don't know** · **Proof it works** · **Risk & undo** · **Next — one thing**.

**Sequential Intake pause:** when intake is triggered (ambiguous / multi-domain / PRP) and finds missing info, status is **`NEEDS YOUR APPROVAL`** + one condensed line `[INTAKE] Goal:… Missing Info:… Stage:… Path:…` + exactly **one** highest-leverage question. Never a verbose checklist; never 3–4 questions.

**Hard bans:** "done"/"verified"/"tests pass" without Proof · hedging · internal rule names to owners · mid-audit permission spam · invented/padded findings.

**Audits:** full = tell ALL by severity; `--simple` = short owner view; ui = plain-English site format.

Grade: `python scripts/check-execution-form.py`. Full map: `skills/adghost-lily/SKILL.md` Output Law.
