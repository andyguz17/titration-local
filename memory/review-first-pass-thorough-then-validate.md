---
name: review-first-pass-thorough-then-validate
description: "PR reviews — first pass asks for everything at once; later passes validate the fixes and the new code only, no digging for more"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e6d1ea93-cf6f-5f00-8ef0-cd1ee9239374
  modified: 2026-12-15T14:23:57.986Z
---

Andy, 2026-12-15, during the second pass of PR 594 (`/review-pr`): the first pass of a review tries to get everything fixed; the second pass is mostly validation. If the PR looks good we do not dig until something turns up ("si buscamos y buscamos siempre vamos a encontrar issues").

**Why:** the second pass of PR 594 came back with 16 findings after a first review of 30 comments; 8 of them were already in the code at the first review and had not been raised, so the author (Gordex) faced a second round for things we could have asked before.

**How to apply:** written into `.claude/skills/review-pr/SKILL.md`, section "First pass and later passes". On a later pass: check each earlier comment, review only the diff since the reviewed commit, label each finding (not fixed / introduced by the fixes / serious and already there). Confirmed by him the same day: something that was already there blocks only when it is really serious (security, PHI, data loss); other pre-existing misses go to him as one short non-blocking list for an issue or to drop. He also asked for short, for-dummies questions in the walk: one or two lines per option, not a full write-up.

Added by him after the second review was posted (2026-12-15): reviews are not hyper-strict on substance either. The author is trusted to have tested; what matters is that the logic is correct, that nothing is incoherent, and code quality with one read. Not every existing detail is a finding, "de otra forma nunca se cerrará el PR". Written into the same section of the skill ("How strict"). My reading: this also lowers the bar of the first pass, not only of later ones.

Related: [[report-from-one-analysis-review]].
