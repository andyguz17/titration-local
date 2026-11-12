# Ticket 01 · Schedule firing

Feature: `analysis-runs` · Epic: `05-schedule-and-home` · Size: M · Depends on: `04-runs-segment/03-re-run-and-download`

## Read first

- `docs/modules/02-analysis/analysis-runs/brief.md` (S6; Contracts and data: the scheduler)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 6, 9
- `docs/decisions/0019-analysis-runs-execution.md` (the schedule rule, the daylight-saving rule, the cross-Organization scan)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/council/2026-10-22-background-run-execution.md` (Robustness: advance `next_fire_at` only when the insert succeeds; `OrganizationClock.At` throws on gaps and overlaps)
- `AGENTS.md` (rules 1, 2, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Infrastructure/Analyses/Runs/AnalysisRunWorker.cs` (the scan hook of ticket 02/02), `Titration.Application/Organizations/OrganizationClock.cs`, `Titration.Infrastructure/Database/Migrations/008_analysis_runs.sql` (`analysis_schedules`)

## Requirement

- The worker's schedule scan, each tick: `select … from analysis_schedules where next_fire_at <= now() for update skip locked` (cross-Organization, by design); for each due row: if the analysis's `lifecycle` is `published`, insert a `queued` run (`trigger` `schedule`, `triggered_by` null, `scheduled_for` = the due instant, `version` the analysis's, `parameters` the analysis's, run blocks from the stored code) in the same transaction; on the unique violation of one active run per analysis, leave `next_fire_at` as it is (it is tried again next tick, so a manual run never swallows a slot); on success, or when the analysis is not published, advance `next_fire_at` to the next occurrence of `weekday` and `time` in `time_zone` after the due instant. The next occurrence applies the daylight-saving rule: a local time that does not exist fires at the next valid instant; an ambiguous one at its first occurrence (compute with `TimeZoneInfo` and the invalid and ambiguous checks; never through `OrganizationClock.At`'s throwing path).
- A schedule whose `next_fire_at` is null at start-up gets its first occurrence computed on the first tick.
- The unique index on `(analysis, scheduled_for)` makes a double fire impossible across instances; a violation of it is logged and ignored.
- Logging: one line per fired schedule (Organization, analysis, run, scheduled_for) and per skip (reason `not_published` or `run_in_progress`).
- `ListRuns`'s `schedule.nextFireAt` reflects the advanced value; `/health` unchanged.
- `services/titration/README.md`, "Runs" section: the schedule rules in three sentences.

## Acceptance

1. Given the seeded TPAD schedule set due now by SQL, when the worker ticks, then within 10 seconds one run exists with `trigger` `schedule`, `scheduled_for` equal to the due instant, and `next_fire_at` is the next Monday 06:00 America/Chicago after it; no second run appears for that slot.
2. Given a schedule due for `pending-by-weekday` (draft), then no run is created and `next_fire_at` advanced.
3. Given a manual run active on TPAD and the schedule due, then no run is inserted and `next_fire_at` stays; after the manual run finishes, the next tick inserts it.
4. Given a schedule at 02:30 America/Chicago due on the spring-forward day (unit test with a fixed clock), then the next occurrence is 03:00 that day; given the fall-back day, the first 01:30.
5. Given two service instances against the same database and a due schedule, then exactly one run is created.

## Constraints

- The scan is the only cross-Organization read besides the claim and the sweep (ADR 0019).
- No cron library; weekday, time and zone are the whole schedule model.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Editing schedules; Home (ticket 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: next-occurrence unit tests including the daylight-saving cases; a persistence test for firing, skipping and the active-run conflict with the Docker PostgreSQL.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
