# Ticket 01 · ADR 0019 and the runs schema

Feature: `analysis-runs` · Epic: `02-run-engine` · Size: M · Depends on: `01-hfs-and-views/04-data-segment-from-hfs`

## Read first

- `docs/modules/02-analysis/analysis-runs/brief.md` (Contracts and data)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 1, 3, 5, 6, 7, 9, 12 and the Contract section
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/council/2026-10-22-background-run-execution.md` (Verdict)
- `AGENTS.md` (rules 1, 2, 3, 8, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/README.md` (format, index), `docs/decisions/0000-template.md`, `0011-postgresql-for-service-persistence.md`, `0014-titration-service.md`, `0017-transform-python-execution.md`
- `services/titration/Titration.Infrastructure/Database/Migrations/004_analyses.sql`, `005_northgate_sample.sql`, `006_sample_outputs_have_no_version.sql`, `007_views_from_hfs.sql`
- `services/titration/Titration.Domain/Analyses/Analysis.cs`, `Block.cs`; `Titration.Application/Analyses/AnalysisDto.cs`, `OutputPayload.cs`, `GetAnalysis/`; `Titration.Infrastructure/Analyses/NpgsqlAnalysisReader.cs`
- Callers of `StoredRun`, `run_at`, `run_version`, `analysis_block_outputs`, `OutputSource` across `services/titration` and `apps/web` (grep; rule 2)

## Requirement

The decision is written down and the runs schema exists:

- `docs/decisions/0019-analysis-runs-execution.md` already exists as a draft committed by `/analyze` on this branch (with its README index row): read it first and complete it where the implementation settles something it states loosely (option names, table names, the health fields), keeping Status Proposed, Date 2026-10-22, under one screen, with: Context (the brief, no engine ADR, HFS exists, ADR 0017's seam); Decision: (1) block SQL executes in HFS through `IAnalysisDataSource` and its HFS adapter, the web never reaches HFS, the SQL dialect is HFS's; (2) compute and measure blocks execute through `IAnalysisCompute`, today a container adapter sharing ADR 0017's supervisor with an analysis image and binding (pandas), replaceable by an adapter to the future execution service without touching handlers, worker or web; (3) the council verdict on background execution, verbatim in its essentials (runs table as the queue, `FOR UPDATE SKIP LOCKED`, lease per step, guarded writes, sweep to "Interrupted", no replay, one-second re-read, no SSE, unique indexes, `Idempotency-Key`, `/health` fields, the daylight-saving rule: a local time that does not exist fires at the next valid instant, an ambiguous one at its first occurrence); (4) HFS is a private dependency without authentication for now and the Organization travels as `X-Tenant-ID`: this amends ADR 0014 item 3, which required identity before any HFS call; (5) the claim, the sweep and the schedule scan read across Organizations, an exception to ADR 0011's rule that every query is Organization-scoped. Alternatives: HFS proxy vs local tables, SSE vs re-read, external queue, requeue once (each one line). Consequences: the reopen conditions of the council file, the conformance suite both compute adapters must pass, the runtime profile to qualify. Row in the README index.
- Migration `008_analysis_runs.sql`, forward-only, Organization id first in every key:
  - `analysis_runs`: `organization_id`, `id` (`run_` + a ULID), `analysis_id`, `kind` (`analysis` | `block`), `block_id` (null unless `block`), `status` (`queued` | `running` | `ok` | `failed`), `trigger` (`schedule` | `person`), `triggered_by` (text, null for schedule), `queued_at`, `started_at`, `finished_at`, `lease_until`, `claimed_by` (instance id), `scheduled_for` (null unless the schedule created it), `version` (nullable text), `parameters` jsonb `{periodStart, periodEnd, serviceLine}`, `data_as_of` (nullable), `reason` (nullable text), `re_run_of` (nullable run id). Partial unique index: one row per `(organization_id, analysis_id)` where `status in ('queued','running')`; unique `(organization_id, analysis_id, scheduled_for)` where `scheduled_for is not null`; index on `(status, queued_at)`.
  - `analysis_run_blocks`: run id, `block_id`, `position`, `title`, `type`, `code` (the code executed), `status` (`queued` | `running` | `ok` | `failed` | `not_run`), `started_at`, `finished_at`, `elapsed_ms`, `row_count`, `reason`, `details` (bounded text: stderr tail or the statement message).
  - `analysis_run_outputs`: run id, `block_id`, `position`, `name`, `kind` (`table` | `chart` | `measures`), `title`, `payload` jsonb (same shapes `OutputPayload` reads today).
  - `analysis_schedules`: `organization_id`, `analysis_id`, `weekday` (1–7), `time` (local), `time_zone` (IANA), `next_fire_at`, `last_run_id`. Seed rows for `tests-pending-at-discharge` (Monday 06:00 America/Chicago) and `pending-tests-riverside` (Monday 06:30), `next_fire_at` computed by the service at start when null.
  - Drops `analysis_block_outputs` and the columns `analyses.run_at`, `analyses.run_version`; the seeded sample outputs are gone. Updates `pending-tests-riverside`'s block 1 code to `select encounter_id, collected_ts from v_pending_at_discharge limit 100` so its scheduled run fails for real (the column does not exist).
- Domain and Application: `Run`, `RunBlock`, `RunOutput`, `Schedule` entities with the status rules (only `queued → running → ok | failed`, `failed` may carry a reason, a block after a failure is `not_run`); `IRunReader` / `IRunWriter` interfaces in `Titration.Application/Analyses/Runs/`; Npgsql implementations. `GetAnalysis` now fills each block's `result` from the latest finished run that produced that block (per block: the newest `ok` run block with outputs; `parametersChanged` is true when that run's parameters differ from the analysis's) and `RunDto` is replaced by `BlockResultDto { runId, ranAt, version, dataAsOf, parametersChanged, outputs }`; a never-run block has `result: null`. The web's generated types follow; `apps/web` compiles by reading `result` where it read the stored run and outputs (keep the pages working; their new behaviour arrives in epic 03).
- `services/titration/README.md`: the runs tables and the ADR link.

## Acceptance

1. Given a fresh database, when the service starts, then `\dt` lists `analysis_runs`, `analysis_run_blocks`, `analysis_run_outputs`, `analysis_schedules` and no `analysis_block_outputs`; `analysis_schedules` has two rows with `next_fire_at` set in the future.
2. Given `GET /analyses/tests-pending-at-discharge`, then every block has `result: null` and the response has no `run` field.
3. Given the OpenAPI document, then `BlockResult` exists with `runId`, `ranAt`, `version`, `dataAsOf`, `parametersChanged`, `outputs`.
4. Given `docs/decisions/0019-analysis-runs-execution.md`, then it has the six sections and the README index row; `docs/decisions/0014-titration-service.md` is unchanged (ADRs are never edited into a different decision).
5. Given `apps/web`, then `pnpm --filter @titration/web check` and `test` pass with blocks reading "Not run yet".

## Constraints

- One fact in one place (rule 3): results live only in run tables.
- Migration forward-only, applied once with the existing checksum mechanism; no edits to `004`–`007`.
- No worker, no execution yet (tickets 02 to 05).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Claiming or executing runs; endpoints that create runs; the schedule loop.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: migration test lists the tables and indexes; `GetAnalysis` with an in-memory run reader returns `result` for a block with an `ok` run and `parametersChanged` when parameters differ; the web tests updated.
- `pnpm --filter @titration/titration check`, `test`, `pnpm --filter @titration/web check`, `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
