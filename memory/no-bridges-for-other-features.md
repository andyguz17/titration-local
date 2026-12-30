---
name: no-bridges-for-other-features
description: "What belongs to another, unbuilt feature is never built as a temporary bridge; not shown, or at most \"coming\""
metadata:
  node_type: memory
  type: feedback
  originSessionId: 913810e5-23e0-4b93-ab9d-36ba67fe2df6
  modified: 2026-12-15T12:02:18.520Z
---

Andy, 2026-12-15, reviewing PR 582 (`playbook-analyses-only`): the PR put the Guide as a new field of the studio's About "until Details exists", taking part of board P8, which belongs to `playbook-auto-name-and-details`. He rejected it: "si no es parte del feature no deberíamos hacer puentes, simplemente no mostrarlo, o en todo caso poner algo de coming up, no debemos mentir solo para tratar de mostrar algo".

**Why:** the other feature has its own brief and boards and must be planned; a stand-in is a lie on the screen and design decided inside a pull request.

**How to apply:** in /analyze, /execute and /review-pr, when a design gap of a brief touches something another feature owns, do not build a temporary version. Leave it out, or at most a "coming" note, and say so. In a review it is a finding to fix, not a question about which bridge. Added as house rule 14 of `.claude/skills/review-pr/SKILL.md`. Related: [[paint-disabled-until-live]], [[mockup-is-guide-use-logic]].
