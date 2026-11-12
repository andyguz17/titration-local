# Ticket 03 · Query blocks

Feature: `analysis-runs` · Epic: `02-run-engine` · Size: M · Depends on: `02-run-engine/02-run-worker`

## Read first

- `docs/modules/02-analysis/analysis-runs/brief.md` (Scope: execution of query blocks; S4)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 1, 5 and the Contract section (stable reasons)
- `docs/decisions/0019-analysis-runs-execution.md`
- `AGENTS.md` (rules 1, 2, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Analyses/Data/IAnalysisDataSource.cs` (ticket 01/03), `Titration.Application/Analyses/Runs/` (`IBlockExecutor`, `RunExecutor` from ticket 02), `Titration.Application/Analyses/OutputPayload.cs` (the table payload shape: `{columns:[{name,type,meaning}], rows:[[...]], totalRows}`)
- `services/titration/Titration.Infrastructure/Database/Migrations/005_northgate_sample.sql` (the seeded query blocks: `tests-pending-at-discharge-b2`, `pending-tests-riverside-b1`)
- `F:/Helios/hfs/crates/rest/src/handlers/sof/run.rs` (limits: `_limit`, max rows 100,000, 30 s)

## Requirement

A query block runs its SQL in HFS and its result is a table output:

- `SqlBlockExecutor` (Application, registered for block type `query`): binds the analysis's parameters as `:period_start`, `:period_end` (ISO dates) and `:service_line` (`all` when the analysis says all), names every known view the SQL mentions, calls `IAnalysisDataSource.RunSql` with `maxRows` from typed options `AnalysisRuns:MaxOutputRows` (default 100,000) and writes one output: `name` = the block's existing `source_output` convention (the seed uses `pending` for block 2; when the block has no declared output name, `table`), `kind` `table`, `title` = the block title, payload with the columns (types from HFS's result, meanings from the view's columns when the column name matches), the rows, `totalRows` = rows returned. The run block records `row_count` and `elapsed_ms`. The step deadline is the `Hfs:TimeoutSeconds`.
- The seeded query code of `tests-pending-at-discharge-b2` is migrated (`009_query_blocks_dialect.sql`) to the dialect HFS executes and to use the parameters: `select * from v_pending_at_discharge where discharge_ts >= :period_start and discharge_ts < :period_end and (:service_line = 'all' or service_line = :service_line)`; the same filter idiom is documented in the README as "the parameter filter" so other tickets (profile, compute view reads) use the same words.
- Failures become stable reasons on the run block: HFS statement error → `details` = HFS's one-line message, `reason` = `Failed: <first 120 characters of the message>`; unknown view → `View <name> is not available`; HFS unreachable → `Data is not available`; HFS timeout → `Timed out after 30 s` (the HFS statement timeout, from options, never hard-coded). The run then stops as ticket 02 defines.
- Parameters and SQL are never logged; the log line carries the block id, row count and elapsed time.

## Acceptance

1. Given the TPAD data loaded and a run of `tests-pending-at-discharge` whose only non-commentary block is block 2 (insert the run and its run blocks by SQL), when the worker executes it, then the run is `ok`, the output of block 2 has `kind` `table`, nine columns with meanings, `totalRows` between 2,500 and 5,000 and `row_count` equal to it, `elapsed_ms` above 0.
2. Given the same with the analysis's service line set to `Hospital Medicine`, then `totalRows` is smaller than in acceptance 1 and above 0.
3. Given a run block whose code is `select collected_ts from v_pending_at_discharge`, then the block is `failed` with `reason` starting `Failed:` and mentioning `collected_ts`, `details` holding the message, and the run `failed`.
4. Given a run block whose code names a view that does not exist (`select * from nothing_here`), then reason `View nothing_here is not available`.
5. Given HFS stopped, then the block fails with `Data is not available` and the run `failed`.

## Constraints

- No SQL rewriting beyond binding parameters; the dialect is HFS's (documented, not translated).
- The parameter names are the three above, fixed for every analysis; no others.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Compute, chart, measure blocks (05); endpoints (06).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: executor tests with an in-memory data source (binding, output shape, each failure mapping); one integration test against the HFS container with the CLI's bundles.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
