---
name: analysis-content-is-the-assistants
description: the inside of an analysis is code the Assistant writes; never style, force or test its look; the product styles only what surrounds it
metadata:
  type: feedback
---

Andy, 2026-12-15, reviewing PR #592: the content of an analysis (selectors, colours, charts, layout) depends entirely on the Assistant's answer. If the person asks for everything in neon, nothing may object or block it. We style what is around it: the conversation, the general layout and its colours.

**Why:** reporting that the period selectors of an analysis were grey while board C26 draws them white was taking the board literally; an analysis on a board is an example of a result.

**How to apply:** no brief, acceptance line, test or review finding holds the inside of an analysis to a look. Rule 20 of the review-pr skill. Related: [[assistant-judgement-not-scripted]], [[artboard-copy-is-guidance]], [[mockup-is-guide-use-logic]].
