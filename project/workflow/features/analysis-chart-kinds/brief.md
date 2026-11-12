# Analysis chart kinds: a catalog drawn by ECharts behind an adapter

Slug: `analysis-chart-kinds` · Created: 2026-11-10 · Branch: `feat/analysis-chart-kinds` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds`

## Request

`gh issues: 97` — "Analysis chart block is limited to three hard-coded kinds (line, bar, stacked-bar)". The chart block of an analysis can only be line, bar or stacked-bar; the list is repeated by hand in the spec, the renderer, the run's data rules and the Assistant's `analysis-chart` skill. Hospital analyses need distributions and control charts. Direction: an open registry of kinds with data rules per shape of data, read by the renderer, the run and the skill.

During the briefing the owner added: use Apache ECharts as the drawing library (a full repository of charts), keep it interchangeable behind an adapter, give the Assistant a catalog so it picks the kind that fits the request without trial and error, and make the charts carry the app's look.

## Understanding

An analysis can draw fifteen kinds of chart instead of three. The analyst or the Assistant still writes Titration's own chart spec; the kind comes from one catalog, and the app draws every kind with Apache ECharts themed with Titration's tokens. ECharts lives in one adapter, so replacing the library later touches nothing else. The run rejects a chart whose data does not fit its kind with the reasons, the Assistant reads the catalog in its skill, and the library's Storybook gallery shows every kind.

## Scope

In:
- One catalog of chart kinds in `packages/ui`, grouped by shape of data; the spec, its generated JSON Schema and a generated catalog file come from it.
- Fifteen kinds: line, area, stacked-area, bar, stacked-bar, horizontal-bar, bar-line, scatter, bubble, histogram, box-plot, heatmap, funnel, waterfall, control.
- An ECharts adapter that draws every kind as SVG with a theme built from the design tokens, light and dark.
- The old own-SVG charts (line, bar, stacked bar), their geometry recipes and their pixel checks are removed; nothing of the previous approach stays.
- Data rules per shape in the library and in the run, kept equal by the shared cases file.
- Selecting a mark (point, bar, bin, box, cell, step) and asking the Assistant about it, on every kind.
- A seeded sample analysis, "Chart kinds sample", with one chart per shape of data.
- The `analysis-chart` skill teaches the catalog: a table generated from it and one worked example per shape.
- A new ADR, one sentence in AGENTS.md rule 10, a Decision log row in the Analysis brief, design system §7, pending rows 18 and 158 closed, ROADMAP line moved.

Out:
- Kinds over hierarchies, networks and flows (treemap, sunburst, sankey, graph, radar, gauge), small multiples and lollipop: follow-up issue; each is one more catalog entry.
- A chart explorer page inside the product (pending row 181).
- A form or picker that builds a chart: the brief forbids forms that build UI; a kind is chosen in the spec.
- Charts that compute: a chart only draws the table it receives. Bins, quartiles and control limits come from an earlier SQL or Compute block.
- Raw ECharts options in a spec, pie charts, 3D, gradients, dual axes, more than six series: the design system rules stand.
- Migration of stored charts: every deploy starts from an empty database.
- The shadcn wrapper `packages/ui/src/components/chart/recharts.tsx` and the Sources chart: untouched.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which library draws the charts? | Apache ECharts, for every kind | The owner wants a full repository of charts; own SVG per kind does not scale. Amends ADR 0012 |
| 2 | What does the Assistant (or the analyst) write? | Titration's chart spec with a `kind` from the catalog; never an ECharts option, no "custom" escape | The run keeps validating data, the design rules hold, selection and trust caption stay ours |
| 3 | What if the library changes tomorrow? | ECharts is confined to one adapter folder, `packages/ui/src/components/chart/echarts/`. Spec, catalog, data rules, the service, the skill and stored data carry no ECharts vocabulary | Replacing the library is rewriting that folder; verified by a grep |
| 4 | How does the Assistant know what exists and how to write it without trial and error? | The skill carries a table generated from the catalog (kind, when to use it, columns it requires) and one worked example per shape of data; a check fails when the table is stale. No ECharts-specific skill | Kinds of one shape are written the same way, so six examples teach fifteen kinds |
| 5 | Who owns the look? | The adapter builds the ECharts theme from the design tokens (six series tokens in order, type, axes, grid, light and dark); no hex | The charts must look like the app |
| 6 | What happens to line, bar and stacked bar? | Redrawn by ECharts; the own-SVG components, recipes and pixel-perfect checks are deleted. Fidelity for charts means "uses the theme" | One engine; pixel-copying a library is not viable |
| 7 | Stored charts? | No migration; samples and seeds are rewritten where the spec changes. `schemaVersion` stays 1 and the three existing kinds keep their fields | Every deploy drops the previous data |
| 8 | Where is the catalog visible, and how is the design approved? | The Storybook gallery of `packages/ui` (`Charts/Catalog`, one story per kind). No artboard per kind; AGENTS.md rule 10 gets a sentence for chart kinds and the Analysis brief a Decision log row | Dozens of kinds cannot each have an artboard |
| 9 | Which kinds first? | The fifteen tabular kinds listed in Scope | They cover the issue; hierarchies, networks and flows need new data shapes |
| 10 | Does a chart compute? | No. A chart draws; an earlier SQL or Compute block prepares the table, and each catalog entry states the columns it requires | Numbers stay visible, auditable rows; the Assistant deduces the earlier block from the requirements |
| 11 | Renderer and bundle | ECharts SVG renderer, modular imports of the catalog's chart types only | Crisp text, a DOM the validators can read, smaller bundle |
| 12 | Error copy | Unchanged: "This chart could not be drawn", "This chart's data could not be drawn", `Chart spec is not valid`, `Chart data cannot be drawn: <reasons>` | Already shipped and asserted |

## Chart catalog

The single source is the catalog module in `packages/ui/src/components/chart/`. Common fields of every spec, unchanged: `schemaVersion` (1), `kind`, `id`, `title`, `description`, `footnote`, `data.datasetId`, `x`, `y`, `series` (`key`, `field`, `label`, `token` chart-1..chart-6), `references`, `annotations`, `interaction`. A field that only fed the old geometry recipes (`layout`, recipe names) is removed.

| Shape | Kind | When to use | Columns the dataset must have (spec fields) | Data rules beyond "field exists and is numeric" |
|---|---|---|---|---|
| series | `line` | A value over an ordered x | `x.field`, 1–6 `series[].field` | x ids unique (today's rules, unchanged) |
| series | `area` | A volume over an ordered x | same as line | same as line |
| series | `stacked-area` | Parts of a total over time | same, 2–6 series | values ≥ 0 |
| series | `bar` | One value per category | `x.field`, exactly 1 series, optional `partialField` | today's rules, unchanged |
| series | `stacked-bar` | Parts of a total per category | `x.field`, 1–6 series | today's rules, unchanged |
| series | `horizontal-bar` | Ranked categories with long labels | same as bar | same as bar |
| series | `bar-line` | A count with a rate of the same unit, one shared axis | `x.field`, 2–6 series, each with `mark`: `bar` or `line`, at least one of each | x ids unique; never a second axis |
| points | `scatter` | Relation between two measures | `x.field`, `y.field` numeric; optional `group.field` | at most six groups |
| points | `bubble` | Scatter with a third measure | scatter plus `size.field` | size ≥ 0 |
| distribution | `histogram` | Distribution of one measure, already binned | `bin.startField`, `bin.endField`, 1 series (the count) | start < end; bins do not overlap; count ≥ 0 |
| distribution | `box-plot` | Distribution per category, already summarised | `x.field`, `box.minField`, `box.q1Field`, `box.medianField`, `box.q3Field`, `box.maxField` | min ≤ q1 ≤ median ≤ q3 ≤ max; x ids unique |
| matrix | `heatmap` | A value across two categories | `x.field`, `y.field`, `value.field` | each (x, y) pair once |
| steps | `funnel` | Counts through ordered steps | `x.field`, 1 series | values ≥ 0; x ids unique; row order is step order |
| steps | `waterfall` | Signed changes from a start to a total | `x.field`, 1 series, optional `totalField` (boolean) | x ids unique |
| control | `control` | A measure over time against control limits | `x.field`, 1 series, `limits.centerField`, `limits.upperField`, `limits.lowerField` | lower ≤ center ≤ upper per row; x ids unique |

Generated from the catalog and committed, verified by `pnpm --filter @helios/ui check`: `packages/ui/schemas/chart-spec.v1.json` (the JSON Schema the service embeds) and `packages/ui/schemas/chart-catalog.v1.json` (`{ schemaVersion: 1, kinds: [{ kind, shape, use, requires }] }`, read by the skill check).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | Catalog, spec, data rules, ECharts adapter, gallery, removal of the old charts | `packages/ui/README.md` (l.39, 60–82), `packages/ui/src/components/chart/` (`chart-spec.ts`, `chart-from-spec.tsx`, `chart-geometry.ts`, `chart-data-cases.test.ts`), `packages/ui/schemas/`, `packages/ui/scripts/chart-schema.mjs`, `.agents/skills/ui/SKILL.md` |
| `services/titration` | Data rules per shape in the run, embedded schema, sample analysis | `services/titration/README.md` (l.237–266), `Titration.Application/Analyses/Runs/Execution/ChartDataRules.cs`, `ChartSpecs.cs`, `Titration.Infrastructure/Analyses/Runs/JsonChartSpecSchema.cs`, `Titration.Tests/Analyses/ChartDataCasesTests.cs`, `Titration.Infrastructure/Database/Migrations/005_northgate_sample.sql`, `Database/NorthgateAnalysesSample.cs`, `.agents/skills/backend/SKILL.md` |
| `apps/web` | Editor, Document and run detail draw through the new renderer; selection of a mark | `apps/web/src/pages/analyses/` (`BlockOutputView.tsx`, `SelectableChart.tsx`, `blocks.ts`, `block-verdict.ts`, `RunDetail.tsx`, `AnalysisDocument.tsx`), `docs/modules/00-shell/assistant-selection-ask/brief.md` |
| `services/assistant` | The chart skill teaches the catalog | `services/assistant/.agent/README.md`, `.agent/skills/blocks/analysis-chart/SKILL.md`, `.agent/skills/TEMPLATE.md`, `src/conversation/infrastructure/agent-knowledge-files.spec.ts` |
| `docs/`, `AGENTS.md`, `ROADMAP.md` | Decisions on record | `docs/decisions/0012-helios-ui-component-library.md`, `docs/design/modules/02-analysis/brief.md` (points 4–5, Decision log), `docs/design/01-design-system.md` §7, `docs/design/05-pending.md` rows 18, 158, `AGENTS.md` rule 10 |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-decisions-on-record` | The ADR, the rule, the brief and the roadmap say what was decided | 1 |
| `02-catalog-and-spec` | One catalog; the generated schema lists the fifteen kinds; data rules per shape | 2 |
| `03-adapter-and-gallery` | ECharts draws every kind with the app's theme; the gallery shows them; the old charts are gone | 4 |
| `04-run-validates` | The run accepts well-formed charts of every shape and fails the others with reasons; the sample analysis exists | 2 |
| `05-editor-draws-and-selects` | The web draws the sample analysis and lets a person ask about a mark | 2 |
| `06-assistant-picks-the-kind` | The Assistant writes the right kind, with its earlier block, at the first attempt | 1 |

After the pull request is opened, the ROADMAP line of #97 moves from Now to Shipped with the date and the pull request number (rule in `ROADMAP.md`, "How this file stays true"); the orchestrator does it with the committer because the number is unknown before.

## Design gaps recorded

Rows added to `docs/design/05-pending.md` (commit `574d3613` on `feat/analysis-chart-kinds`):

- 181: a chart explorer inside the product, deferred by the owner.
- 182: wording of the selection heading for marks that are not points; ships with the existing "Ask about this point".

Rows 18 and 158 (chart spec format, chart data rules) are closed by ticket `01-decisions-on-record/01-adr-rule-and-brief`.

## Open questions

None. The briefing does not end with open questions.
