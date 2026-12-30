---
name: review-check-boards-before-asking
description: "PR reviews: verify a design point against every board and the stylesheet before asking Andy; never take the author's 'not drawn, to confirm' as true"
metadata:
  type: feedback
---

Andy, 2026-12-16, during `/review-pr 635` (conversation-look): "siento que me estás preguntando cosas que están descritas en los canvas, verifica si el layout propuesto sí va como está descrito en el layout del canvas".

**Why:** I passed on the author's list of "to confirm" decisions as questions; at least two were drawn (the Library page in `Artifact-FromLibrary`, the answer as a bubble in `Studio-Publish-Answered`), while real spacing differences from the boards went unmentioned.

**How to apply:** render the boards and measure them against the app's captures first. Matches are not asked; differences are findings with both measures; only what nothing settles goes to Andy. Written into `.claude/skills/review-pr/SKILL.md`, rule 8. Related: [[board-vs-app-review-rule]], [[mockup-is-guide-use-logic]].
