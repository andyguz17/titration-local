# Ticket 02 · Sample analysis with one chart per shape

Feature: `analysis-chart-kinds` · Epic: `04-run-validates` · Size: M · Depends on: `04-run-validates/01-run-data-rules`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` (sections "Decisions from the briefing" and "Chart catalog"; it is the contract of this feature)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md` (l.254–256: sample analyses stay only with `SeedSamples`)
- `services/titration/Titration.Infrastructure/Database/Migrations/` (`005_northgate_sample.sql` l.100–112 and l.164–267, `010_tpad_blocks_pandas.sql` l.75 for a Compute block that feeds a chart; latest is `027_retire_ingestion.sql`), `Database/NorthgateAnalysesSample.cs`
- `services/titration/Titration.Tests/Analyses/` (`TryBlockSamples.cs`, `StoredAnalysisSample.cs`, `AnalysisReadAndCreateHandlerTests.cs`)

## Requirement

The Northgate sample gains one analysis that shows the catalog at work and that every later validation uses.

- Name: "Chart kinds sample", organisation `northgate-health`, added by a new migration (`028_…`) and removed with the other samples when samples are not seeded (`NorthgateAnalysesSample`).
- Blocks, in order: a Compute block before each chart that builds its table from fixed, fictional numbers written in the block (no view, no HFS data, so the analysis runs on a fresh stack), then the chart block that draws it. The compute blocks are titled after their table; the one before the histogram is titled "Stay length bins" and outputs the columns `start`, `end` and `stays`.

| Chart block title | Kind |
|---|---|
| Stays by week | `area` |
| Stay length against age | `scatter` |
| Stay length distribution | `histogram` |
| Stay length by unit | `box-plot` |
| Admissions by weekday and hour | `heatmap` |
| Discharge steps | `funnel` |
| Weekly pending rate against limits | `control` |

- "Stays by week" uses x ids `W01` to `W12`; the heatmap uses weekdays `Mon`…`Sun` and hours `00`…`23` in steps of four; the box plot uses units `ICU`, `Medicine`, `Surgery`, `Pediatrics`; the funnel steps are `Admitted`, `Discharge order`, `Medication reconciled`, `Discharged`; the control chart has twelve weeks with exactly one point above the upper limit.
- Every chart block is in the Document.
- A full run of the analysis ends with no failed block.
- Every other stored sample, seed or test fixture with a chart spec is valid against the new schema (fix the ones that are not; `line` samples need no change unless they carry a removed field).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a stack started with samples, when `GET /analyses` is called for `northgate-health`, then the list contains "Chart kinds sample".
2. Given that analysis, when it is read, then it has the seven chart blocks of the table, each with the kind of the table in its code, and a block titled "Stay length bins".
3. Given a run of the analysis, when it ends, then no block has status `failed` and the run has seven chart outputs.
4. Given a histogram chart tried after "Stay length bins" with start and end swapped, then the answer is `failed` with a reason starting `Chart data cannot be drawn:`.
5. Given a chart tried with kind `pie`, then the answer is `failed` with a reason starting `Chart spec is not valid`.
6. `pnpm --filter @titration/titration test` exits 0.

## Constraints

- Fictional aggregate numbers only; no person-level rows, no names (rule 12 and the design system's trust rules).
- Existing migrations are not edited unless the workspace's README says samples are rewritten in place; otherwise fix samples through the new migration.
- Product vocabulary in titles and descriptions.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Web changes, the skill.
- More than the seven charts.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
