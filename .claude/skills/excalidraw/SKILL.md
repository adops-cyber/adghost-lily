---
name: excalidraw
description: "Diagram-first architecture. Generate valid Excalidraw (.excalidraw JSON) diagrams to map data flows, state machines, sequence/request paths, ER models, and component trees BEFORE writing backend or complex frontend code. Trigger on diagram, excalidraw, data flow, state machine, architecture diagram, sequence diagram, ER diagram, component tree, visual PRD/TRD, or /lily diagram. Used by AdGhost Lily's planning and UI/architecture stages."
---

# Excalidraw — Diagram-First Architecture (v3.0)

<tldr>Before backend or complex frontend code, emit a valid .excalidraw diagram of the data flow / state machine / component tree, then build against it.</tldr>

Aliases: `/lily diagram` · "draw it" · "diagram-first"

## When to use (and when not to)

Use a diagram **before code** when the work has structure that's cheaper to see than to read:

- **Data flow / request path** — how a request moves across client → API → service → DB → external.
- **State machine** — order/payment/job lifecycle with allowed transitions.
- **ER / schema model** — entities + relationships before migrations.
- **Sequence** — multi-actor handshakes (auth, webhooks, retries).
- **Component tree** — non-trivial frontend hierarchy + state ownership.

Skip it for a 1–2 file change, a copy tweak, or anything already obvious. A diagram you don't reference is wasted tokens — only draw what de-risks the build.

## Hard rules

1. **Diagram is a deliverable file, never inline chat spam.** Write the JSON to `docs/diagrams/<name>.excalidraw` (or the artifact path the user names). In chat, show only a short text outline of nodes/edges + the file path. The raw `elements` array can be hundreds of lines — keep it out of the response body (token discipline).
2. **Valid JSON or it didn't happen.** The file must parse and open in Excalidraw / excalidraw.com. Verify with `python -c "import json;json.load(open(PATH))"` before claiming done.
3. **Ground it.** Diagram only nodes/edges that exist in the brief, the code, or an approved plan. Never invent a service, table, or state. Unknown piece → label it `?` and ask, don't fabricate.
4. **Small and legible.** Prefer ≤ ~15 nodes per diagram; split a big system into focused views (one for data flow, one for state) rather than one unreadable mega-canvas.

## Minimal valid `.excalidraw` file

Excalidraw is forgiving: omitted optional fields take defaults, but each element needs its geometry + identity fields. This skeleton renders in the app and is the safe base to extend:

```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "adghost-lily",
  "elements": [
    {
      "id": "node-client", "type": "rectangle",
      "x": 80, "y": 80, "width": 160, "height": 70, "angle": 0,
      "strokeColor": "#1e1e1e", "backgroundColor": "#a5d8ff",
      "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
      "roughness": 1, "opacity": 100, "groupIds": [], "frameId": null,
      "roundness": { "type": 3 }, "seed": 1001, "version": 1,
      "versionNonce": 1, "isDeleted": false, "boundElements": [],
      "updated": 1, "link": null, "locked": false
    },
    {
      "id": "label-client", "type": "text",
      "x": 100, "y": 100, "width": 120, "height": 25, "angle": 0,
      "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
      "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
      "roughness": 1, "opacity": 100, "groupIds": [], "frameId": null,
      "roundness": null, "seed": 1002, "version": 1, "versionNonce": 2,
      "isDeleted": false, "boundElements": [], "updated": 1, "link": null,
      "locked": false, "text": "Client", "fontSize": 20, "fontFamily": 1,
      "textAlign": "left", "verticalAlign": "top", "containerId": "node-client",
      "originalText": "Client", "lineHeight": 1.25, "baseline": 18
    },
    {
      "id": "node-api", "type": "rectangle",
      "x": 360, "y": 80, "width": 160, "height": 70, "angle": 0,
      "strokeColor": "#1e1e1e", "backgroundColor": "#b2f2bb",
      "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
      "roughness": 1, "opacity": 100, "groupIds": [], "frameId": null,
      "roundness": { "type": 3 }, "seed": 1003, "version": 1,
      "versionNonce": 3, "isDeleted": false, "boundElements": [],
      "updated": 1, "link": null, "locked": false
    },
    {
      "id": "edge-1", "type": "arrow",
      "x": 245, "y": 115, "width": 110, "height": 0, "angle": 0,
      "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
      "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
      "roughness": 1, "opacity": 100, "groupIds": [], "frameId": null,
      "roundness": { "type": 2 }, "seed": 1004, "version": 1,
      "versionNonce": 4, "isDeleted": false, "boundElements": [],
      "updated": 1, "link": null, "locked": false,
      "points": [[0, 0], [110, 0]], "lastCommittedPoint": null,
      "startBinding": { "elementId": "node-client", "focus": 0, "gap": 5 },
      "endBinding": { "elementId": "node-api", "focus": 0, "gap": 5 },
      "startArrowhead": null, "endArrowhead": "arrow"
    }
  ],
  "appState": { "viewBackgroundColor": "#ffffff", "gridSize": null },
  "files": {}
}
```

### Authoring notes
- **Nodes:** `rectangle` (service/component), `diamond` (decision/state guard), `ellipse` (start/end), `text` for labels. Bind a label to its box via the text element's `containerId` and add `{ "id": "label-x", "type": "text" }` to the box's `boundElements`.
- **Edges:** `arrow` with `points: [[0,0],[dx,dy]]` and `startBinding`/`endBinding.elementId` pointing at node ids so the arrow follows nodes when moved. Label an edge with a separate bound `text`.
- **Color is meaning, not decoration:** keep a small legend (e.g. blue = client, green = service, yellow = datastore, red = external). Reuse the same palette across a project's diagrams.
- **IDs:** unique strings; `seed`/`versionNonce`/`updated` can be any integers.
- Uncertain about a newer field? Omit it — Excalidraw applies a default. Don't guess a value that could break parsing.

## Output contract (Lily Output Law)

```txt
DONE & VERIFIED   (or DONE — NOT VERIFIED if JSON not validated)

What I did: drew <diagram type> for <scope>.
What I looked at: brief / files the nodes came from.
What I found/changed: node + edge outline (text), file written to docs/diagrams/<name>.excalidraw
Sure / Guessing / Don't know: which nodes are confirmed vs assumed.
Proof it works: `python -c "import json;json.load(open('<path>'))"` -> OK (valid JSON)
Risk & undo: Low — delete the file to undo.
Next — one thing: build against the diagram, or confirm an assumed node.
```

## Visual PRD / TRD

For `templates/PRD.md` and `templates/TRD.md`, embed the diagram by **reference**, not by pasting the JSON: add a "Visual model" section linking the `.excalidraw` file plus a 3–5 line text description of the flow. Keeps the doc readable and the token cost low.
