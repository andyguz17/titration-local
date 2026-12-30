---
name: canvas-motion-proposals
description: Motion ideas in a Claude Design canvas must be CSS-only with a drawn pointer on a loop; script-driven animation does not show; tell Andy to reload after each publish
metadata:
  node_type: memory
  type: feedback
  originSessionId: 005d337d-7c71-4c43-98a2-3dd34d19c562
  modified: 2026-11-23T19:43:14.445Z
---

When a proposal canvas has to show motion (pointer trail, floating shapes, a push), draw it with CSS keyframes only: a drawn pointer (inline SVG) that crosses the artboard on a loop, each element timed with `animation-delay` from a CSS variable, and a static fallback (base `opacity`) that reads as a still of the same moment.

**Why:** 2026-11-23 (manual validation of conversation-page): the first Start-pointer artboard used a `<canvas>` painted from the artboard's script with `onMouseMove`; Andy saw no animation at all ("el canvas no muestra animación alguna"). The CSS-only rewrite worked at once ("ahora sí se ve genial"). After a later publish he saw the trail out of step with the pointer; a reload fixed it, my reading being that the open canvas restarts only the elements that changed.

**How to apply:** no JS-driven animation in a `.dc.html`; show a speed-dependent effect as two passes in one loop (slow, then fast); after each publish that touches animated elements tell him to reload the canvas before judging. I cannot see the canvas: say so and ask him to confirm what moved. Andy's taste from that session: collisions need physics (push proportional to pointer speed, damped spring back), idle floating must visibly move, shapes near the orb must differ in form and colour from the pointer trail. Related: [[undrawn-ui-options-in-canvas]], [[canvas-proposal-quality]], [[publish-to-canvas]].

Added 2026-12-22 (/analyze of issue #778, and the #776 session saw the same): an animated board that is the first board of the canvas (`Main.dc.html`) showed frozen to Andy, three publishes in a row, while it played in a local headless Chrome. Putting a still board first and the animated one as a board of its own made it play. Correlation, cause never found. Apply: never make `Main.dc.html` the animated board. To check a loop myself, pause the animations and set `currentTime` with Playwright (`document.getAnimations()`), then look at stills at chosen seconds.
