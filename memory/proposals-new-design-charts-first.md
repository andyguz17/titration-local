---
name: proposals-new-design-charts-first
description: UI proposals use the conversation-first design, never the earlier Admin/sidebar boards; internal dev screens open on charts with drill-down, not walls of text
metadata:
  type: feedback
---

Andy rejected the first proposal for the Assistant study screens (2026-12-21, /analyze of issue #753): I had drawn them inside Admin on the earlier-design Credentials board, as a list of text lines per step.

His points: there is no Admin page in the new product yet, so a new screen is its own tab with its own path, not an Admin section; the board used the old design, not the conversation-first one, and did not follow the new product's philosophy; it was hard to read and not attractive. "Los desarrolladores somos más lazy: es más fácil ver gráficas y de ahí hacer drill down a datos que leer montón de texto de entrada."

**Why:** the earlier-design canvases (Admin, Sources, Monitoring...) are waiting for their redesign; drawing on them reads as the old product. A study tool is used by skimming.

**How to apply:** base every proposal on `docs/design/mockups/conversation-first/project/` boards and its CSS (the current shell). For a screen that studies data (telemetry, usage), open on charts and summaries and let the person drill down to rows and then to raw content; raw text is the last level. Never assume Admin as the home of a new internal screen. Related: [[canvas-proposal-quality]], [[undrawn-ui-options-in-canvas]], [[product-flip-chat-first]].

**Confirmed 2026-12-21 ("That's what I'm talking, mucho mejor"), after five rounds on the same canvas:** what landed was the six vivid series hues with one meaning each (as the TPAD playbook page uses them), gradients on the hero chart, a soft tint for the picked row (never a left accent line, never rounded marks, never black or grey as the selection), CSS animations that mean something (bars growing in, a playhead replaying the answer, a pulse on what failed), boards that work on Play, and labels in plain words ("question", "the person waited", never "turn", "cycle" or "model request"). Greys and a dark brick red read as "no care". He asks to be told how to read a screen for dummies before judging it.
