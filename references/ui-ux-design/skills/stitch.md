# Google Stitch — vibe design + DESIGN.md export (merged into Lily)

Source: https://stitch.withgoogle.com/ (Google Labs; Gemini-powered). An AI UI design tool: prompt / voice / sketch / image → high-fidelity UI, interactive prototypes, and front-end code (HTML/CSS/Tailwind). Origin of the `DESIGN.md` convention; has an MCP server + exports to Figma and Antigravity.

**When Lily uses it:** as the upstream way a user can generate or refine a *visual* system and export a `DESIGN.md` Lily then builds against. Lily itself writes code; Stitch is for the visual exploration + system the user brings in.

## Main things to carry into Lily's flow
- **Adjective-driven styling.** Set the vibe with non-technical descriptors ("playful", "industrial", "Japandi", "retro-futurist", "warm and clinical") → maps to a color + type system. Capture the chosen adjectives in `DESIGN.md` (the "vibe" field).
- **Mood-based palettes.** Generate the palette + type hierarchy from the desired emotional response, not from category reflex.
- **Visual consistency.** Harmonize imagery, icons, and components to one aesthetic theme — the whole UI shares one system.
- **Prompt/sketch → UI → iterate.** Refine conversationally ("make buttons larger", "add a search bar") rather than hand-editing.
- **DESIGN.md handoff.** Export the system as `DESIGN.md`, drop it in the repo, and have Lily implement/refactor against it.

## How to suggest it to the user
If the user wants to explore the *look* visually before code: "Paste this vibe prompt into Google Stitch to generate the live interface, then export its DESIGN.md and I'll build it." Then Lily takes the `DESIGN.md` as source of truth.
