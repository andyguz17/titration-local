# Ticket 01 · Chart skill from the catalog

Feature: `analysis-chart-kinds` · Epic: `06-assistant-picks-the-kind` · Size: M · Depends on: `02-catalog-and-spec/02-data-rules-by-shape`, `05-editor-draws-and-selects/01-editor-document-run`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 1, 2, 3, 9, 13)
- `services/assistant/.agent/README.md` (l.16–21: under 150 lines, essentials in the first 20, product vocabulary, the index matches the folders), `services/assistant/.agent/skills/TEMPLATE.md`, `docs/decisions/0020-*.md`
- `services/assistant/.agent/skills/blocks/analysis-chart/SKILL.md` (l.3 "the three kinds", l.28–43 examples, l.48 choosing a kind)
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (l.134–142, l.459–531: phrases asserted, e.g. "ids on x are unique", "Chart data cannot be drawn"), `knowledge-index.spec.ts`
- `packages/ui/schemas/chart-catalog.v1.json` and the brief's "Chart catalog" table
- `docs/design/05-pending.md` row 161 (block skills teach the unique-x rule)

## Requirement

The `analysis-chart` skill teaches the Assistant the catalog so it writes the right chart at the first attempt.

- A table with one row per kind — kind, when to use it, columns the dataset must have — whose rows equal `packages/ui/schemas/chart-catalog.v1.json`. A test of `services/assistant` fails when the table and the catalog file differ (a kind missing, extra, or with a different `use` or `requires`), so the skill cannot go stale.
- One worked example per shape of data (series, points, distribution, matrix, steps, control), not per kind, each a complete valid spec. The three "one per kind" examples go away.
- How to choose: the question decides the kind (trend over time → line or area; parts of a total → stacked; ranking → horizontal-bar; relation → scatter; distribution → histogram or box-plot; two categories → heatmap; ordered steps → funnel; changes to a total → waterfall; stability against limits → control).
- A chart only draws: when the kind requires columns the analysis does not have yet (bins, quartiles, limits), the Assistant first writes the SQL or Compute block that produces them, then the chart. The skill states this rule once and names the three kinds it applies to most (histogram, box-plot, control).
- What happens when it is wrong stays: the run answers `Chart spec is not valid` or `Chart data cannot be drawn` with the reasons; the phrases the existing tests assert stay in the skill.
- Under 150 lines, the essentials in the first 20, and no mention of the drawing library anywhere in `services/assistant/.agent/`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given the skill, then it contains each of the fifteen kind ids and has fewer than 150 lines.
2. Given `services/assistant/.agent/`, then no file contains "echarts" (any case).
3. Given the catalog file with one `use` sentence changed by hand, when `pnpm --filter @titration/assistant test` runs, then it fails; restored, it passes.
4. `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` exit 0.
5. Given "Chart kinds sample" in the web with a finished run, when the Assistant is asked "Add a chart of how stay length is distributed, using the table from the first block." and the Plan is approved, then the analysis gains a chart block whose code has the kind `histogram`, preceded by a block that produces its bins; the chart block's last run did not fail.
6. Given that Conversation, then no block of the analysis showed "Chart spec is not valid" or "Chart data cannot be drawn" (first attempt).

## Constraints

- Skill writing rules of `services/assistant/.agent/README.md`; product vocabulary (Assistant, Conversation, Plan).
- The skill reads the catalog file of `packages/ui`; it does not copy rules that the run already reports.
- No change to tools, prompts or the harness: the skill file and its test only.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- New Assistant tools, evals, or changes to other block skills.
- Teaching kinds outside the catalog.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
