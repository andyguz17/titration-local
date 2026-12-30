---
name: loading-states-need-motion
description: "A loading or working state must show motion that reads as work in progress; reusing the Start orb as is was rejected (2026-12-08, issue #542)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5594c669-57ed-45ab-8a1e-bcbc1d888f29
  modified: 2026-12-08T17:25:52.456Z
---

On 2026-12-08 (issue #542, "The Assistant is writing the page") I drew the loading state as the Start orb centred with its floating dots and a line under it. Andy rejected it in the canvas: "parece una copia del principio, no tiene ninguna animación que dé indicios de carga, vas a tener que ser más creativo".

**Why:** a state that looks like another screen (Start) and only idles does not say that something is being made; he judges the canvas as the product.

**How to apply:** for a loading or working state, do not reuse an existing composition unchanged; the motion itself must say what is happening (something being written, built, progressing). Offer two or three animated options in a temporary canvas, CSS keyframes only, before touching the module canvas or the code. My reading, not his words: the issue's own text ("reuse the orb of Start") is a starting point, not the design. Related: [[canvas-motion-proposals]], [[undrawn-ui-options-in-canvas]], [[canvas-proposal-quality]].
