---
name: report-starts-complete
description: "2026-12-15, issue 612 / PR 613: a report starts with every part of the analysis and the person takes out or puts back in the studio; a control alone stays out; general rule on failed tools in assistant.md"
metadata:
  type: project
---

Andy, 2026-12-15 (issue #612, PR #613): a new report holds every part of the analysis, tables included; in the report studio the person leaves parts out (Take out) and puts them back (+ or asking), "porque no siempre vamos a querer colocar todo". No rule by kind of part. A report has no Library mark.

**Why:** the person chooses and the Assistant follows; business refusals live in the service behind the tool, and the Assistant reports them in its own words.

**How to apply:** when planning `report-studio-page` and `report-studio-add-part`, start from their briefs (already updated). I read "seleccionar/deseleccionar" as Take out and +, with no ticks; I told Andy so and he did not object. Seen live: a chart drawn with plain markup splits into several blocks (bars and axis labels apart), which the studio would move separately; relates to issue #603.

Validation with all nine slots taken: import `stack.py` from a scratch script, ports +1000, own volumes, page-renderer 3001 shifted too, and the orphan sweep off. Build `packages/ui` in the fresh worktree first. A running turn is stored as `stopped` until it ends, so wait for `answered`. Related: [[workflow-slots-and-cleanup]], [[web-serves-ui-dist]], [[assistant-judgement-not-scripted]].
