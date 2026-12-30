---
name: undrawn-ui-options-in-canvas
description: "When a briefing proposes UI that no artboard draws, show the options in a temporary Claude Design canvas instead of describing them in text"
metadata:
  node_type: memory
  type: feedback
  originSessionId: f6eb1abc-3e51-42f7-800c-555d8975501f
  modified: 2026-10-21T14:26:31.648Z
---

When `/analyze` (or any briefing) has to propose UI that is not on the canvases (a new state, a new label, a control), present the two or three options drawn in a temporary design artifact (Artifact quickstart with intent "design", the Design type) and let Andy pick from the picture. Text options alone are not enough.

**Why:** Andy asked for it on 2026-10-21 during the analysis-workbook briefing ("preséntame las opciones en un canvas temporal con Claude Design para tener una mejor visualización"). Undrawn UI is exactly where a wrong guess costs the most (AGENTS.md rule 10).

**How to apply:** draw each option as a small artboard of the affected area only (the block row, the head, the detail band), in the Helios tokens, light theme, with the option label outside the artboard. The chosen option still goes to `docs/design/05-pending.md` as a row; the temporary canvas is not a design source. Related: [[gradual-walkthrough]], [[canvas-proposal-quality]], [[ux-rules]].

Added 2026-11-10 (review of Angela's Sources/Transforms pass): the same holds for any question about how a screen should look. Andy: "recuerda siempre pasarme el canvas para comparar". Never ask a visual question in text alone; point to (or add) the pair in the canvas that shows both sides, board on the left and a 2x capture of the real app on the right. The output of such a review is only a description of what we ask Angela to change; she makes the PR.

Added 2026-12-14 (`/analyze assistant-more-options`): when Andy is on his phone he cannot use canvas links ("estoy en teléfono, no me muestres canvas, muéstrame screenshots"; second time, also in `assistant-options`). Still build the proposal canvas, but render each board to a PNG (crop to the affected block, 2x) and send the pictures with SendUserFile in the same turn as the question; mention the canvas link only as a footnote. Render recipe: [[assistant-options-analyzed]] pitfall (staging of `reference_shots.py`, `uv run --with playwright`, `executable_path` of chromium_headless_shell-1248).
