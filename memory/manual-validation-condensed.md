---
name: manual-validation-condensed
description: "In /manual-validation, give Andy very few, short, high-value UI checks; never long multi-step scripts nor redundant repeats of what validators covered"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 692ffe7b-a877-44d0-a0ce-5b4a240226e3
  modified: 2026-10-24T15:15:03.487Z
---

Andy wants the manual validation to be fast and high-value. 2026-10-22 (analysis-workbook): the scenario-by-scenario walk was too slow ("trata de resumir los casos restantes en pocos tests que sean útiles"). 2026-10-23 (analysis-runs): one big end-to-end block of seven numbered steps was also wrong: "me dejas tests complejos y muy largos, no me agrada tener que leer tanto, quiero algo mas eficiente y de alto valor".

**Why:** every scenario already passed a black-box validator; Andy's time is for what a machine judges badly (visual feel, fidelity to the artboard, flow between pages), not for re-reading specs.

**How to apply:** run every backend and deterministic check myself first ([[manual-validation-split]], Playwright for exact UI texts). Then give Andy at most one short check per epic, 3 to 4 lines each: where to go, what to do, what should look right. No exact counts, texts or sub-steps unless the look depends on them. Prefer "open X, run it, does it look like the artboard?" over step lists. Record epics pass or fail as usual.

2026-10-24 (analysis-versions): one 9-step UI walk grouped by epic, each step "do this / ✔ you should see", worked ("TODO LO DEMÁS PASA, con esto podemos cerrar"). Andy's added rule: polish findings he mentions during the walk (overlaps, stale counters, ugly confirmation box) become GitHub issues via `gh issue create` (#33-#35), never fixes in the PR under validation, and the epic still records pass.

2026-10-26 (analysis-plans): sending all epics at once with a full walk was wrong again ("Muestrame los TCs epica por epica, y que no sea redundante, no quiero monton de TCs, esto es un trabajo manual"). Give ONE epic at a time, one check of 2 to 3 lines, wait for pass/fail, then the next; drop any check whose behaviour another epic already shows (the attach row is seen in the Describe it flow).
