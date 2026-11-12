# Ticket 02 · Home reads runs

Feature: `analysis-runs` · Epic: `05-schedule-and-home` · Size: M · Depends on: `05-schedule-and-home/01-schedule-firing`

## Read first

- `docs/design/modules/01-home/brief.md` (Needs you: "run failed" rows; Coming up: next scheduled runs with their last outcome; the error text "Could not load scheduled runs. Retry.")
- `docs/modules/02-analysis/analysis-runs/brief.md` (Scope: Home reads real data; S6)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decision 10; `docs/design/05-pending.md` rows 3 and 101
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/ui/SKILL.md`
- `services/titration/Titration.Application/Home/` (ListAttentionHandler, ListUpcomingHandler and their reader interfaces), `Titration.Infrastructure/Home/SampleAttentionReader.cs`, `SampleUpcomingReader.cs`, `NpgsqlClinicalDraftAttentionReader.cs` (the pattern of a real reader merged with the samples), `Titration.Api/Home/HomeEndpoints.cs`
- `apps/web/src/pages/home/NeedsYou.tsx`, `ComingUp.tsx`, `apps/web/src/stores/home.ts` (what the rows already render; the shapes must not change)
- Callers of the attention and upcoming DTOs (rule 2)

## Requirement

- `IScheduledRunsAttentionReader` (Application) with an Npgsql implementation: one "Run failed" row (tone danger) per analysis of the Organization that has a schedule and whose most recent finished run was triggered by the schedule and failed: title "<Weekday> run of <analysis title> failed", text "<reason> · scheduled <HH:MM>", action "Open run" targeting `/analyses/<id>/runs/<run id>`; the row disappears when a later run of that analysis finished ok (any trigger). `ListAttentionHandler` merges it with the clinical-draft reader and the remaining sample rows; the sample "Run failed" row of `SampleAttentionReader` is removed (the other sample rows stay, as they belong to modules not built yet).
- `IUpcomingRunsReader` with an Npgsql implementation: one row per schedule of the Organization, sorted by `next_fire_at`: when = `next_fire_at`, title the analysis title, outcome text "last run ok" | "last run failed" (tone warn) | "never run" from the most recent finished scheduled run, target `/analyses/<id>/runs`. `ListUpcomingHandler` uses it and keeps the CDS sample row of `SampleUpcomingReader` (shadow preview) until CDS exists; the two Analysis sample rows are removed.
- The response shapes of `/home/attention` and `/home/upcoming` do not change (the web renders them as today); 503 `database_unavailable` as today.
- Logging: none beyond the request log; readers are queries.

## Acceptance

1. Given the seeded schedules and no runs, when `GET /home/upcoming`, then two Analysis rows: Tests Pending at Discharge (next Monday 06:00, "never run") and Pending Tests · Riverside (next Monday 06:30, "never run"), plus the CDS sample row; no "Minimum Retest Interval" row anywhere.
2. Given a scheduled run of TPAD that finished ok, then its row reads "last run ok".
3. Given the Riverside schedule fired and failed, when `GET /home/attention`, then one row `kind` "run failed", title "Monday run of Pending Tests · Riverside failed", text mentioning `collected_ts` and "scheduled 06:30", action "Open run" with the run's URL; `/home/upcoming` reads "last run failed" for Riverside.
4. Given a later ok run of Riverside (a person's run with fixed code), then the attention row is gone and upcoming reads "last run ok".
5. Given the Home page, then Needs you and Coming up render these rows as before (no web change needed beyond types); the "Open run" button opens the run detail.

## Constraints

- Organization-scoped reads; vocabulary of the Home brief ("Run failed", "Open run", "last run ok").
- The rows for other modules stay sample and marked as the workbook left them.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Stale schedule rows (phase 2, pending row 3); Re-run from Home (the Home brief's action proposes; the Assistant).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: reader tests with the Docker PostgreSQL (the four states), handler tests for the merge.
- `pnpm --filter @titration/titration check`, `test`, `pnpm --filter @titration/web check`, `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
