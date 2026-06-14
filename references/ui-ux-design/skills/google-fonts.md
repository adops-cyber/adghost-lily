# Google Fonts — pairings + loading (merged into Lily)

Source: https://fonts.google.com/ . Free, production-ready font families. Lily bans the AI-default fonts and pairs a display + body face.

**When Lily uses it:** every build — pick a pairing in `DESIGN.md` (`--font-display`, `--font-body`, `--font-mono`).

## Banned defaults (AI tells)
`Inter`, `Roboto`, `Arial`, `system-ui` alone, monospace "for developer vibes". Don't use them unless the project already standardizes on one.

## Pairings by register (pick one, commit)
| Vibe | Display | Body |
|---|---|---|
| Modern SaaS | Geist · Space Grotesk · Plus Jakarta Sans | Geist · Inter Tight · DM Sans |
| Editorial / brand | Newsreader · Source Serif 4 · Fraunces | a clean grotesque/sans |
| Luxury | Cormorant · Playfair Display | Montserrat · Inter Tight |
| Technical / terminal | (mono only when the aesthetic IS the point) | JetBrains Mono · IBM Plex Mono |
| Friendly / playful | Bricolage Grotesque · Clash-style display | Plus Jakarta Sans · DM Sans |

## Rules
- 2 weights per face max; subset to used weights; `font-display: swap`.
- Display tracking ≤ −0.02em; never extreme negative letter-spacing on body.
- Pairing, not a single font, unless single-font IS the design (true terminal aesthetic).
- Load via `next/font`, `@fontsource/*`, or a single `<link>` to fonts.googleapis.com; self-host for speed when possible.
- Hierarchy via scale + weight (≥1.25 step ratio), not color alone.
