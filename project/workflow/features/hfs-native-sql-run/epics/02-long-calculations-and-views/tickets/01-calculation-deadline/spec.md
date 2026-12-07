# Ticket 01 · Calculations get a limit of their own

Feature: `hfs-native-sql-run` · Epic: `02-long-calculations-and-views` · Size: M · Depends on: `01-postgresql-dialect/01-hfs-on-postgresql-everywhere`

## Read first

- `AGENTS.md` (rules 1, 2, 11, 12, 13, 14, 20)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/aspire-apphost/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/brief.md` (decision 4)
- `infra/compose/README.md`, section "HFS limits" (lines 59-116): the three HFS limits of 30 s, the waits of titration, the seed and the MCP 5 seconds above
- `services/titration/Titration.Infrastructure/Hfs/HfsOptions.cs` (`Hfs:TimeoutSeconds`, 35), `services/titration/Titration.Infrastructure/Hfs/HfsCalls.cs:42` (it is the HttpClient timeout of every call) and `:275-304` (how a timeout is recognised)
- `services/titration/Titration.Infrastructure/InfrastructureServiceCollectionExtensions.cs:258-262` (`SqlBlockOptions.Deadline` and `ViewProfileOptions` take `Hfs:TimeoutSeconds`)
- `services/titration/Titration.Application/Analyses/Calculations/Execution/CalculationExecutor.cs:25,42-58`, `services/titration/Titration.Application/Analyses/Runs/Execution/SqlBlockExecutor.cs:45-54`
- `services/titration/Titration.Infrastructure/Analyses/Calculations/CalculationRequestWorker.cs:86` (the lease is the claim deadline plus the executor's deadline)
- `apphost/apphost.cs:78-96,210`, `infra/compose/compose.yaml:50-66,269`
- `services/mcp/Configuration/UpstreamOptions.cs`, `services/mcp/Configuration/CalculationWaitOptions.cs` (`Calculations__WaitSeconds`, 60), `services/mcp/README.md`
- Tests: `services/titration/Titration.Tests/Hfs/HfsViewsIntegrationTests.cs:301,318` (timeout cases), `services/titration/Titration.Tests/Analyses/SqlBlockExecutorTests.cs`, `CalculationRequestsPersistenceTests.cs`

## Requirement

Two kinds of read reach HFS, and each gets its own limit:

- **Calculations**: the SQL of a calculation of a page analysis and of a SQL block of a run. They run in the background; nobody holds a request open for them. Limit: a new setting `Hfs:CalculationTimeoutSeconds`, default 605, validated at startup like its sibling.
- **Interactive reads**: everything else Titration asks HFS (catalog, sample rows, facts, count, the data and view profiles, the test read of a new view, the data and resource shapes). Limit: `Hfs:TimeoutSeconds`, 35, unchanged.

HFS has only server-wide limits, so they rise to the calculation limit and Titration cuts its interactive reads itself: `HFS_REQUEST_TIMEOUT`, `HFS_SOF_SQLQUERY_TIMEOUT_SECS` and `HFS_PG_STATEMENT_TIMEOUT_MS` are set to 600 seconds (the third in milliseconds) in the apphost and in the Compose stack, and Titration's calculation limit sits 5 seconds above, as its interactive limit sits 5 above 30 today.

What follows from it and must hold:

1. A calculation that needs more than 35 seconds and less than the limit ends `ok`.
2. A calculation that passes the limit ends failed with the existing "ran out of time" reason, naming the real limit.
3. The worker's lease covers the new deadline, so a long calculation is not claimed twice.
4. The mcp service's own wait for HFS (`hfs_run_sql`) stays 30 seconds, and `titration_run_calculation` keeps answering `running` after `Calculations__WaitSeconds`.
5. The seed's waits are unchanged.
6. `infra/compose/README.md` ("HFS limits": the table and the sentence that derives the limits), `services/titration/README.md` and `services/mcp/README.md` state the two limits and where each applies.

## Acceptance

1. The HFS container of the stack runs with the three limits set to 600 seconds.
2. A SQL calculation sized to take between 40 and 90 seconds is `running` after 35 seconds and ends `ok`.
3. The same statement through `hfs_run_sql` answers an error that names time within 40 seconds.
4. The sample rows of a view still answer within 35 seconds or fail with the time-out answer, never later.
5. Tests cover: an interactive read is cut at `Hfs:TimeoutSeconds` while a calculation is not; a calculation past its limit fails with the time reason; the lease covers the calculation deadline.

## Constraints

- The numbers are settings, with these defaults; ticket `05-release-pin-and-measure/02-measure-20m` sets the final values from measurements. No number is hard-coded in a class.
- One HttpClient per upstream stays (do not create a client per call); a per-call deadline is the mechanism.
- The failure wording a person and the Assistant read is the existing one; do not add a new failure kind.
- Docs tell the truth (rule 13): every place that says "30 seconds" for a calculation is corrected.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `$sql-export` or any asynchronous operation of HFS.
- Whether HFS stops a statement whose caller went away (measured in ticket 05/02).
- The page's loading state of a calculation (pending row 260).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green; `dotnet build` of `apphost` is green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
