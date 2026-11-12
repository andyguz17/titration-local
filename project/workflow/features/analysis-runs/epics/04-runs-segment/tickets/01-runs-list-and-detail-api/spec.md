# Ticket 01 · Runs list, download and Re-run API

Feature: `analysis-runs` · Epic: `04-runs-segment` · Size: M · Depends on: `02-run-engine/06-run-and-run-block-handlers`

## Read first

- `docs/modules/02-analysis/analysis-runs/brief.md` (Contracts and data: list runs, get run, download output; S6)
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 12 (filters All / Failed / Previews, the schedule line), "Agent interactions" table (Re-run)
- `docs/design/mockups/analysis/Runs.dc.html` ("Download CSV")
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 8, 9 and the Contract section; `docs/design/05-pending.md` row 104
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Analyses/Runs/` (tickets of epic 02), `Titration.Api/Analyses/AnalysesEndpoints.cs`, `Titration.Application/Organizations/OrganizationClock.cs` (zone, next occurrence)

## Requirement

- Query `ListRuns` (`GET /analyses/{id}/runs?filter=all|failed|previews`): `{ items: [{ id, kind, status, trigger, triggeredBy, queuedAt, startedAt, finishedAt, durationMs, version, parameters, reason, reRunOf }], counts: { all, failed, previews }, schedule: { weekday, time, timeZone, nextFireAt } | null, observedAt, zone }`, newest first by `queuedAt`; `previews` is always 0 and the filter returns an empty list (pending row 104); block runs (`kind` `block`) are listed too. 404 `analysis_not_found` otherwise.
- Query `DownloadOutput` (`GET /analyses/{id}/runs/{runId}/outputs/{name}/csv`): `text/csv; charset=utf-8`, `Content-Disposition: attachment; filename="<analysis id>_<run id>_<name>.csv"`; a table output → header of column names then rows, RFC 4180 quoting, no BOM; a measures output → `name,value,unit`; a chart output → its first dataset as a table. 404 `output_not_found`.
- Command `ReRun` (`POST /analyses/{id}/runs/{runId}/re-run`, `Idempotency-Key`): creates a new run (`trigger` `person`, `triggeredBy` the caller) with the original run's `kind`, `blockId`, `version`, `parameters` and run blocks' `code` copied exactly, `re_run_of` = the original id; the same 409 / 503 rules as `RunAnalysis`; 202 with the new run.
- OpenAPI: `ListRuns`, `DownloadOutput`, `ReRun`; `RunSummary`, `RunCounts`, `ScheduleLine` schemas.
- Logging: one line per Re-run (ids) and per download (Organization, analysis, run, output name, row count); never rows.

## Acceptance

1. Given an ok run and a failed run, when `GET …/runs`, then two items newest first, `counts` `{ all: 2, failed: 1, previews: 0 }`, `schedule` with `weekday` 1, `time` `06:00`, `timeZone` `America/Chicago`, `nextFireAt` a Monday 06:00 Chicago instant in the future; `?filter=failed` returns one; `?filter=previews` returns none.
2. Given the ok run's `pending` output, when the CSV is downloaded, then the first line is the nine column names, the number of data lines equals the output's `totalRows`, and the header `Content-Disposition` names `tests-pending-at-discharge_<run id>_pending.csv`.
3. Given the `summary` output, then the CSV has the header `name,value,unit`.
4. Given the analysis's period changed after the ok run, when `POST …/re-run` on it, then 202 with `parameters` equal to the original run's, `reRunOf` the original id, and `blocks[].code` equal to the original run's codes; it finishes ok.
5. Given `GET …/runs` for `pending-by-weekday` (never run), then `items: []`, counts zero, `schedule: null`.

## Constraints

- Organization-scoped; the schedule read is the seeded row (no editing); the next occurrence follows the daylight-saving rule of ADR 0019.
- CSV content is pseudonymous data as stored; no transformation.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Pages (02, 03); firing schedules (epic 05); Compare, Pin.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: handler tests (ordering, filters, counts, CSV quoting, re-run copying), endpoint tests (content type, disposition, 404s, replay).
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
