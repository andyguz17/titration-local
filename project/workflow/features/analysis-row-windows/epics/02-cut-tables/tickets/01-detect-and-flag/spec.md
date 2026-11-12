# Ticket 01 · Detect a query over the row limit and flag the table

Feature: `analysis-row-windows` · Epic: `02-cut-tables` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-row-windows/brief.md` (decisions 2, 6, 11)
- `docs/decisions/0014-titration-service.md` (context line on HFS limits, point 5, the 2026-10-26 amendment), `0029-analysis-blocks-as-limited-processes.md` (point 4)
- `services/titration/Titration.Application/Analyses/Runs/Execution/` (`SqlBlockExecutor.cs`, `SqlTables.cs`, `SqlBlockOptions.cs`, `ComputeInputs.cs` lines 79 to 88: the one-row-more pattern already used for compute inputs, `ComputeBlockExecutor.cs`)
- `services/titration/Titration.Application/Analyses/` (`AnalysisDto.cs`: `TableDto`, `OutputDto.From`; `OutputPayload.cs`; `Runs/RunDto.cs`)
- `services/titration/Titration.Infrastructure/Analyses/Runs/AnalysisRunsOptions.cs`, `Titration.Infrastructure/Analyses/Runtime/analysis_program.py` (line 80: the compute payload already stores `truncated`)
- `services/titration/Titration.Infrastructure/Hfs/` (`SqlRunRequest.cs`, `HfsAnalysisDataSource.cs`)
- `apphost/apphost.cs` (the `hfs` container, lines 63 to 72), `infra/compose/compose.yaml` (the `hfs` service), `infra/compose/.env.example`, `infra/compose/README.md`
- `services/titration/Titration.Tests/Analyses/SqlBlockExecutorTests.cs`, `InMemoryDataSource.cs`, `StoredAnalysisSample.cs`

## Requirement

1. A query block asks its data source for `MaxOutputRows + 1` rows. When more than `MaxOutputRows` arrive, the block keeps the first `MaxOutputRows`, ends `ok` with `rowCount` equal to `MaxOutputRows`, and its stored table payload carries `"truncated": true`. Otherwise the payload carries `"truncated": false`. Nothing else about the stored payload changes.
2. HFS drops rows past its own limit without notice (ADR 0014, context). The `hfs` container gets `HFS_SOF_SQLQUERY_MAX_ROWS=100001` in `apphost/apphost.cs` and in `infra/compose/compose.yaml`, so the extra row can arrive with the default cap. The comment on `AnalysisRunsOptions.MaxOutputRows` and the README row say that the HFS limit must stay above the cap.
3. Every table the service answers states what it holds. `Table` (the schema of `TableDto`) gains three fields, and the table payload inside a run's output carries the same three:
   - `storedRows`: how many rows the stored table holds.
   - `truncated`: true when the block produced more rows than the stored table holds. For a query table, the stored flag. For a compute table, the stored flag. For a stored payload without the flag, true when it holds fewer rows than its `totalRows`.
   - `totalRowsKnown`: false only for a cut query table (its `totalRows` equals `storedRows` and the real total is unknown); true otherwise. A compute table keeps its real `totalRows`.
   `totalRows` keeps its present meaning and value.
4. ADR 0014 gets a dated note under its amendments, not a rewritten decision: query block results now state the row cap of point 5 (one row more, `truncated`, `totalRowsKnown`); keeping such a result out of publish, approve, go live and a run of record remains open.

## Acceptance

1. With `MaxOutputRows` 3 and a source that has 4 or more rows, the block's table holds 3 rows, `rowCount` is 3, and the table reads `storedRows` 3, `totalRows` 3, `truncated` true, `totalRowsKnown` false (tests).
2. With `MaxOutputRows` 3 and a source of exactly 3 rows: `truncated` false, `totalRowsKnown` true (tests).
3. On the running stack, a query block that produces 100,500 rows ends `ok` with `rowCount` 100000 and a table with `storedRows` 100000, `truncated` true, `totalRowsKnown` false, both in `GET /analyses/{id}/runs/{runId}` and in the block's result in `GET /analyses/{id}`.
4. On the running stack, a query block that produces 5,000 rows reads `storedRows` 5000, `totalRows` 5000, `truncated` false, `totalRowsKnown` true.
5. A compute table that the program truncated reads `truncated` true, `totalRowsKnown` true and a `totalRows` larger than `storedRows` (tests).
6. The seeded table of Tests Pending at Discharge stored with `totalRows` 3917 and five rows reads `storedRows` 5, `truncated` true, `totalRowsKnown` true (tests).
7. `GET /openapi/v1.json` shows `storedRows`, `truncated` and `totalRowsKnown` in the `Table` schema.

## Constraints

- If the HFS image in use (`ghcr.io/heliossoftware/hfs:0.2.5`) does not honour `HFS_SOF_SQLQUERY_MAX_ROWS` (acceptance 3 fails with the variable set), stop and report what was observed; do not lower the cap or invent another mechanism.
- The CSV download, charts, compute inputs and publish checks keep reading the stored table as they do now.
- Compute blocks are not changed: `analysis_program.py` already stores the flag.
- No literal port or URL in the diff; the apphost change follows the `aspire-apphost` skill.
- Accepted ADRs are not edited into a different decision: add a dated note only.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any copy or web change (ticket `03-tables-load-on-scroll/04-three-pages-and-copy`).
- Trimming rows in the analysis or the run (ticket `03-tables-load-on-scroll/01-first-window-in-documents`).
- Blocking publish or approve on a cut result; raising the cap; counting the real total with a second query.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (those that pin `totalRows` stay valid).
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; `pnpm --filter @titration/web check` is green with the regenerated types.
- `services/titration/README.md` (options table, Query blocks) and `infra/compose/README.md` or `.env.example` (where the HFS variables are listed) are true.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
