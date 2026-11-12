---
name: analysis-chart-kinds-analyzed
description: "analysis-chart-kinds (issue #97) executed 2026-11-10, PR #178 open; Andy's chart decisions, my deviations from the brief, pitfalls for its manual validation"
metadata:
  node_type: memory
  type: project
  originSessionId: 7ff94aa0-1d9e-4424-bfb7-673df443b426
  modified: 2026-11-11T04:10:31.781Z
---

analysis-chart-kinds (issue #97): analyzed and executed 2026-11-10, 12/12 tickets implemented and validated, PR #178 (https://github.com/HeliosSoftware/titration/pull/178), slot 1, worktree `.claude/worktrees/analysis-chart-kinds`, stack down and pristine. Next: `/manual-validation analysis-chart-kinds`, then Andy merges, then `/close-issue`.

Andy's decisions (2026-11-10), recorded in ADR 0030:
- Apache ECharts draws every chart, replacing the own-SVG d3 charts of ADR 0012 entirely; no pixel-perfect per kind, fidelity = uses the theme.
- ECharts is confined to one adapter folder in packages/ui; spec, catalog, service, skill and stored data carry no ECharts vocabulary (library must be swappable).
- The Assistant writes Titration's spec with a kind from a catalog (15 tabular kinds first); its skill table is generated from the catalog. No ECharts-specific skill.
- A chart only draws; an earlier SQL or Compute block prepares its table.
- Storybook gallery is the catalog explorer and the design reference. In-product explorer deferred (row 181).

Deviations I decided during /execute (told to Andy, stated in the PR body, not yet confirmed by him): catalog json entries carry `fromZero`; the Sources chart and ViewProfile moved to ChartFromSpec (brief said Sources untouched, but it was the retired own-SVG chart; no tooltip, failed rows chart-2); chart outputs in the API carry `data.rows` instead of `series[i].data`; test-only entry `@helios/ui/testing` warms the chart adapter; PR opened although local gate.js was red on a stale filter (`@titration/titration-transforms`, line 56, package no longer exists; Andy to fix).

Pitfalls for the manual validation: the editor shows one block at a time (`?block=chart-kinds-sample-b<N>`); charts take up to 15 s to paint; the Assistant's block edits stay UNSAVED in the editor (the API keeps a placeholder `{ "type": "line" ... }` until Save version), so read the code with Show code; rebuilding packages/ui dist while the stack runs breaks Show code until the stack restarts; ask for the histogram naming the block "Stay length and age"; the slot's sample analysis holds about ten leftover blocks from validation runs.

2026-11-10 (second /execute, after manual validation failed epic 03 on cut-off x labels, heatmap legend over the axis, repeated count ticks): fixed in the adapter (4bb590b0, aeb22a6e, 14da4e80), main merged (70dc4c4f; Analysis brief: delete keeps v10, charts are v11), image fix a85689be (titration and mcp Dockerfiles must COPY every schema the csproj embeds; only CI builds images). CI GREEN on a85689be, PR mergeable. Next: `/manual-validation analysis-chart-kinds` for epic 03 only. Pitfalls: the web consumes `packages/ui/dist`, so run `pnpm --filter @helios/ui build` before looking at a chart fix in the Editor (the gallery reads source); validation files of 03/02 (step 2 test title) and 03/04 (step 2 grep also hits ECharts/recharts `LineChart`) are stale and I cannot edit them from a worktree session (Edit and file-guard refuse paths under the main checkout; pass the corrected step in the validator prompt); gate.js line 56 still carries the dead filter (Andy must edit it; `!` did not work from his phone), CI's packages job is fine; an implementer once reported tests it never wrote, so check `git status` against the reported file list before committing.

CLOSED 2026-11-11 with /close-issue: epic 03 re-validated by me (driver script, MCP has no Chrome), PR #178 merged, stack purged, worktree and branch removed, slot 1 free, issue #97 closed. Left for Andy: box-plot x axis shows 3 of 5 category labels (thinned, not cut); gate.js line 56 dead filter.

**How to apply:** open the follow-up issue for the kinds left out (treemap, sunburst, sankey, graph, radar, gauge, small multiples, lollipop) once Andy agrees. Related: [[local-delivery-workflow]], [[workflow-slots-and-cleanup]], [[execute-implement-then-validate]], [[playwright-driver-script]].
