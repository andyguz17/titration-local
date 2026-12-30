---
name: proposals-reuse-existing-details
description: In a proposal canvas, every detail that already exists in the design or the product (New tag, buttons, radii, links, pointer) is drawn exactly as it is; only the new idea is new
metadata:
  type: feedback
---

When I draw a proposal, the parts that already exist in the design and the product must look exactly as they do there. Only what the proposal adds may look new.

**Why:** Andy, 2026-12-28 (brainstorm on playbooks and analyses): "algunas cosas no se ven como hoy están planeadas, por ejemplo el tag de new se ve diferente en nuestro nuevo diseño, básate en lo que existe y está implementado". I had drawn my own saturated gradient "New" tag, 10px radii, a coloured button, heavier count links and a different pointer. He said it was about details that jump out, not about the idea.

**How to apply:** before inventing a class in a proposal, grep `conversation-first.css` and `packages/ui` for the existing one and reuse it: "New" is `.px-new-a__tag` (soft tint of the colours of what is new, strong text; `new-mark.tsx`), buttons are `.cv-pill-btn`, surfaces and marks use `var(--radius-small)` (4px), a count link reads like `.px-replink` (500, 13px icon), the drawn pointer is the `pm-pointer` path. Related: [[canvas-proposal-quality]], [[artboard-copy-is-guidance]], [[analysis-playbook-model-brainstorm]].
