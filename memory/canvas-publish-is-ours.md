---
name: canvas-publish-is-ours
description: "Only Andy's side can publish to the design canvases; never ask a PR author to publish, collect owed publications in issue 612"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3d1ffbb7-3931-4ed0-9e25-432322ce66a7
  modified: 2026-12-15T17:25:53.138Z
---

Publishing boards to the design canvases is something only we (Andy's side) can do. In a review, a PR whose boards are in the repo sources but not on the canvas is not asked to publish: it is noted on the issue that collects owed publications (#612 is closed since; open a new one, or hand Andy the change list when he asks for it, as on 2026-12-15 for #592) and we publish in a PR of our own.

**Why:** in the review of PR 594 we asked the author (Gordex2014) twice to publish the Report boards; he cannot. Andy, 2026-12-15: "la publicación del Canvas es algo que nosotros únicamente podemos hacer a la fecha".

**How to apply:** `/review-pr` rule 18 (local skill). For my own features [[canvas-publish-without-asking]] still holds. Same day, same review: what a planned feature will rebuild is not asked of the PR either; file an issue ordered before that feature and leave a non-blocking note (rule 19; issue #612 holds the three points left by PR 594: first content of a report, the Library mark of a report and the canvas; #611 was folded into it).
