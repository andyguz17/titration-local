---
name: board-vs-app-review-rule
description: "When reviewing a built screen against its artboards, visual and copy differences are always \"fix to match the canvas\" without asking; only differences caused by new or changed logic go to Andy, shown in a canvas"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d52391e3-ebef-4545-af79-da83832015ef
  modified: 2026-11-10T19:10:01.554Z
---

Andy's rule (2026-11-10, reviewing Angela's Sources/Transforms/Monitoring pass on #151): if a difference between the app and the original canvas is aesthetic (an icon here and not there, one text says X and the other Y, layout, alignment, order), the original canvas always wins and it must be corrected. Do not ask him about those one by one; list them as "fix". Only when something departs from the canvas because of new or changed logic (the engine does not report a value, a feature is paused or not built) show it to him so we decide together.

**Why:** he was being asked to rule on every icon and copy difference; the canvas is already his decision.

**How to apply:** triage a review list into (a) fix to match the board, no question, and (b) logic differences, each shown as a pair in a temporary canvas (board left, 2x capture of the real app right) per [[undrawn-ui-options-in-canvas]]. The output of the review is only the description of what we ask the developer to change; she opens the PR. Related: [[artboard-copy-is-guidance]] (stale artboard copy is the exception: honest wording wins and a pending row is raised).

Exception settled 2026-12-15 (PR #592): the 1 px vertical line between a list and its detail is always there; board P1 (`Playbooks-About`) that omits it is the one that is wrong and is to be corrected.
