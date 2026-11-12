---
name: publish-to-canvas
description: Mockup changes go straight to the Claude Design canvas artifact; no Playwright or local screenshots for review
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7bae494e-14ca-4999-a57f-c274947715e1
  modified: 2026-10-13T14:51:55.240Z
---

When revising mockups, update the canvas artifact directly (build with the generator, check_dc.py, publish to the canvas URL, copy sources back to docs/design/mockups/<module>/). Do not render with Playwright/headless Edge or hand Andy local PNGs to review.

**Why:** Andy said on 2026-10-13: "No quiero playwright, la idea es que actualices los mockups, el artifact". He reviews in the canvas, not in local files.

**How to apply:** after each block of screens, publish and give the canvas link plus the per-screen walkthrough ([[gradual-walkthrough]]). Older handoffs that say "render locally and look at every screenshot" are superseded.
