# Ticket 04 · Runs record the version

Feature: `analysis-versions` · Epic: `01-versions-in-the-service` · Size: S · Depends on: `01-versions-in-the-service/01-versions-schema-and-save`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` ("Contracts and data")
- `AGENTS.md` (rules 1, 2, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Analyses/Runs/RunLauncher.cs`, `RunAnalysis.cs`, `RunBlock.cs`, `ReRun.cs`, `RunPresenter.cs`
- `services/titration/Titration.Infrastructure/Analyses/Runs/NpgsqlScheduledRunScan.cs`
- `services/titration/Titration.Application/Analyses/Versions/` (tickets 01 and 02)

## Requirement

Every run records the analysis's latest saved version number at the moment it is queued (`analysis.version`, now a number such as "0.3" or null before the first save). This is already the behaviour for `version`; this ticket makes it hold for the new numbering and connects the two sides:

- A run's `version` is the latest saved number at queue time, or null; Re-run copies the original run's version (existing rule); scheduled runs record the analysis's version (existing rule).
- `GET /analyses/{id}/versions` reports `runCount` per version and `GET /analyses/{id}/versions/{number}` lists the runs of that version, newest first, with `id, status, trigger, triggeredBy, startedAt, finishedAt`.
- The run detail and the block results keep showing the version the way they do today, with the new numbers; where the web or tests expected `v1.2.0`, they expect `1.0` after the seed migration of ticket 01.

## Acceptance

1. Given `pending-by-weekday` with latest version 0.2, when `POST /runs` with `{}` is queued and finishes, then `GET /runs/{id}` has `version` "0.2" and `GET /versions/0.2` lists that run with its `status`; `GET /versions` shows `runCount` 1 for 0.2 and 0 for 0.1.
2. Given an analysis with no version, a run has `version` null and no version lists it.
3. Given a run of 0.2, when a version 0.3 is saved and the run is re-run, then the new run has `version` "0.2" (the original's).
4. The seeded `tests-pending-at-discharge` runs created after a fresh start have `version` "1.0" and appear under `GET /versions/1.0`.

## Constraints

- No change to the run tables beyond what the numbering needs; `version` stays text.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The publish checks (epic 03) and the web (epics 02 and 04).

## Definition of done

- Tests for the version on a run, on a re-run and on the version detail pass; the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
