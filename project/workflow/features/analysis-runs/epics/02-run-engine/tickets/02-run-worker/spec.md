# Ticket 02 · The run worker

Feature: `analysis-runs` · Epic: `02-run-engine` · Size: L · Depends on: `02-run-engine/01-adr-and-run-schema`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 5, 6 and the Contract section
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/council/2026-10-22-background-run-execution.md` (Verdict and the Robustness rebuttal)
- `docs/decisions/0019-analysis-runs-execution.md`, `0017-transform-python-execution.md` (no replay of an indeterminate dispatch)
- `AGENTS.md` (rules 1, 2, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Infrastructure/Database/DatabaseRecovery.cs` (the loop shape, errors caught per tick), `ProductDatabase.cs`, `ProductDatabaseOptions.cs` (`CommandTimeoutSeconds` is 5 s: write per block, never one big transaction), `Titration.Api/Program.cs` (hosted services; a throwing worker stops the host by default)
- `services/titration/Titration.Application/Analyses/Runs/` (from ticket 01), `Titration.Application/Organizations/` (caller context, `OrganizationClock`), `Titration.Api/Organizations/RequestOrganizationContext.cs` (throws without a request: the worker builds its context from the run row)
- `services/titration/Titration.Application/Health/GetHealthHandler.cs`

## Requirement

A hosted worker executes runs from the runs table, robustly:

- `AnalysisRunWorker` (`BackgroundService` in Infrastructure, registered from the composition root), typed options `AnalysisRuns` (`TickSeconds` 1, `MaxConcurrent` 2, `InstanceId` defaulting to machine name plus process id). Each tick, in this order, each step catching its own errors and logging them without stopping the loop: (1) sweep: `update analysis_runs set status='failed', reason='Interrupted', finished_at=now() where status='running' and lease_until < now()`, and the same for their `running` run blocks (`failed`, `Interrupted`) with later blocks `not_run`; (2) the schedule scan (a no-op hook here; ticket 05/01 fills it); (3) if fewer than `MaxConcurrent` executions are in flight, claim one run: `update … set status='running', started_at=now(), claimed_by=:instance, lease_until=now() + :claimDeadline where id = (select id from analysis_runs where status='queued' order by queued_at for update skip locked limit 1) returning *`. The claimed run executes on its own task, outside the loop.
- Execution of a run (`RunExecutor` in Application, orchestrating ports only): build the caller context from the run row (Organization from the row, actor `triggered_by` or "schedule"); for each run block in position order: set it `running` and `lease_until = now() + step deadline` (the step deadline comes from the block executor: this ticket knows only commentary, deadline 5 s), execute through `IBlockExecutor` (an Application interface keyed by block type; this ticket registers only `commentary`, which does nothing and yields no output; tickets 03 and 05 add the rest), write its outcome and outputs; every write is `… where run_id = :id and status = 'running'` and a write that affects zero rows ends the execution quietly (the run was swept). On a block failure: the block `failed` with its reason and details, the remaining blocks `not_run` with reason `Not run · stopped after block N failed` (N = the failing block's position), the run `failed` with the same reason, `finished_at`, `duration`. On success of all: run `ok`. `data_as_of` is written at the start from `IAnalysisDataSource.DataAsOf` for the analysis's views (null when HFS is unavailable; the SQL executor will then fail with `Data is not available`).
- Nothing is ever requeued or retried. Shutdown: the host's stop token cancels executions; a run in flight is left `running` with its lease and is swept on the next start by whichever instance ticks first.
- `/health` adds `"runs": { "workerLastTickAt": <instant>, "oldestQueuedAgeSeconds": <number or null> }`; `status` stays `ok` even when the worker is stale (operability information, not a failing check).
- Logging (rule 12): one structured line per claim, per block start and end (Organization, analysis, run, block ids, status, elapsed), per sweep that changed rows (count and run ids), and per error. Never the code, never rows, never stderr.
- `services/titration/README.md`: a "Runs" section: the loop, the options, the health fields, the sweep rule and that a killed run reads "Interrupted".

## Acceptance

1. Given a run row inserted as `queued` for `tests-pending-at-discharge` whose blocks are all commentary (insert through SQL in tests; the create endpoint arrives in ticket 06), when the worker ticks, then within 5 seconds the run is `running` then `ok`, with `started_at`, `finished_at`, `claimed_by` and one `ok` run block per commentary block, `duration` computed.
2. Given a run `running` whose `lease_until` is in the past (set by SQL), when the worker ticks, then it is `failed` with reason `Interrupted`, its running block `failed` and later blocks `not_run`.
3. Given two instances of the worker (two service processes on different ports against the same database), when ten queued runs for ten analyses exist, then every run is executed exactly once (`claimed_by` names one instance each; no run block is written twice) and at most `MaxConcurrent` per instance run at once.
4. Given the sweep marked a run failed while the executor was mid-block, when the executor writes, then zero rows are affected and the run stays `failed` with `Interrupted`.
5. Given `GET /health`, then `runs.workerLastTickAt` is within the last 5 seconds.
6. Given an exception thrown inside one tick step (a test fake), then the loop continues and the next tick runs.

## Constraints

- The claim, sweep and scan cross Organizations by design (ADR 0019 names the exception); every other read and write is Organization-scoped through the run row.
- `CommandTimeoutSeconds` stays 5 s: one short statement per write.
- No SSE, no in-memory queue, no channel: the table is the queue.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Query, compute, chart and measure execution (03, 05); the create endpoints (06); the schedule scan (05/01).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: executor tests with in-memory ports (success, failure stops later blocks, guarded write returns zero rows); a persistence test with the Docker PostgreSQL covering claim, sweep and two-instance exclusivity.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
