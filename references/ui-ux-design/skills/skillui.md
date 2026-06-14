# SkillUI — reverse-engineer a real design system (merged into Lily)

Source: https://github.com/amaancoderx/npxskillui (MIT). A CLI that crawls any website, git repo, or local codebase and extracts its complete design system into agent-readable markdown + tokens. Pure static analysis (Ultra mode uses Playwright). No API key.

**When Lily uses it:** at the start of a **redesign or "match this site"** task — extract the real tokens first so the rebuild uses exact colors/fonts/spacing/components instead of guesses. This is the concrete fix for "the AI invents a flat look."

## Run
```bash
npx skillui --url https://example.com          # crawl a live site
npx skillui --url https://example.com --mode ultra   # + scroll screenshots, keyframes, hover/focus diffs
npx skillui --dir ./my-app                      # scan local codebase
npx skillui --repo https://github.com/org/repo  # clone + scan
```

## What it outputs (Lily reads these as the DESIGN.md set)
| File | Contents |
|---|---|
| `DESIGN.md` | Colors, typography, spacing, border radius, components |
| `ANIMATIONS.md` | CSS keyframes, scroll triggers, GSAP/Lottie/Three.js detection |
| `LAYOUT.md` | Flex/grid containers, page structure, spacing relationships |
| `COMPONENTS.md` | DOM patterns, HTML fingerprints, class analysis |
| `INTERACTIONS.md` | Hover/focus state diffs (before/after style snapshots) |
| `VISUAL_GUIDE.md` | Screenshots embedded in sequence |
| `tokens/*.json` · `fonts/` | Tokens as JSON; Google Fonts bundled locally |

## How Lily uses the output
1. Treat the extracted `DESIGN.md` + tokens as the locked system; build/redesign against it (code references tokens by name).
2. Use `INTERACTIONS.md` to reproduce the 8 states; `ANIMATIONS.md` to match motion (within the motion budget — see `taste-skill.md`).
3. **Honesty/legal:** extract for the user's own site or a public reference for the user's own brand — never clone someone else's identity and pass it off as the user's. Strip invented metrics/logos.
