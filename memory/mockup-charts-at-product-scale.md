---
name: mockup-charts-at-product-scale
description: "In a board, a chart inside the analysis page is drawn at the page's own scale, never the options box's small drawing blown up; adding to an analysis follows the preview's pull motion"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 80e2a7c3-675c-44fd-86de-e94ce556fbc1
  modified: 2026-12-22T18:01:24.472Z
---

Andy, 2026-12-22 (/analyze of issue #778, proposal canvas): the two charts added to the analysis were the box's small drawings (`px-mini`, viewBox 320) stretched to 520 px, so text and bars came out huge. "Las gráficas llegan escaladas super gigantes, no parece tener correlación con la escala del producto, eso no puede pasar."

Same message: a proposal where the added parts simply appeared ("de la nada") was rejected; adding from the box of options must follow the same idea as adding a preview (board A15: the page goes to the place, a space opens, the piece crosses from the conversation and settles).

**Why:** he judges the canvas as the product; a wrong scale or a different motion for the same kind of action reads as incoherent.

**How to apply:** in the page of an analysis draw charts with the `cv-chart` class at viewBox 708 (11 px text, 14 px bars), like the trend chart beside them. Note the existing board A31 `Options-Chosen` has the same blown-up drawings (my reading: it needs the same fix when folded). For any new "add to the analysis" path, start from A15's motion. Related: [[canvas-proposal-quality]], [[canvas-motion-proposals]], [[example-data-coherent]].

Outcome 2026-12-22: issue #778 was handed to the session of #776 (`feat/preview-eye-travel`) by Andy's decision, one PR for both; handover in `.claude/workflow/features/options-add-feedback/handoff.md`. No worktree or tickets exist for `options-add-feedback`.
