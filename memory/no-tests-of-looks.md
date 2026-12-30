---
name: no-tests-of-looks
description: tests that check colours, borders, shadows or CSS classes give no value; never write them, ask for their removal in reviews
metadata:
  type: feedback
---

Andy, 2026-12-15 (PR #592, about 1,550 lines of tests for 116 lines of product): "no tiene sentido testear colores, no dan nada de valor".

**Why:** they only repeat the CSS, break on every design change and cost CI minutes.

**How to apply:** never write them in /execute, and ask for their removal in /review-pr (rule 21). The look is checked by comparing with the canvas. Related: [[analysis-content-is-the-assistants]], [[ci-minutes]], [[tests-deterministic-platform]].
