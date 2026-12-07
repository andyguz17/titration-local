# Ticket 02 · A saved view is usable in the same conversation

Feature: `views-made-by-the-assistant` · Epic: `02-view-door` · Size: M · Depends on: `02-view-door/01-create-view`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `docs/decisions/0037-views-made-by-the-assistant.md` (the decision this feature builds)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0031-code-service.md`, decision 6 (the kept catalog)
- `services/titration/Titration.Infrastructure/Hfs/CachedViewCatalog.cs` (kept 30 s, no way to forget today)
- `services/titration/Titration.Application/Analyses/GetDataProfile/DataProfiler.cs` and `DataProfileKeeper.cs`
- `services/titration/Titration.Application/Analyses/WriteCalculation/SqlCalculationCheck.cs` (reads the kept catalog)

## Requirement

When `CreateView` succeeds, titration forgets the kept list of views of that Organization and profiles the new view on its own, adding it to the kept data profile. The Assistant's next step (reading the profile, writing a calculation that names the view) works without waiting for the 30 seconds of the catalog or for a full re-profile.

## Acceptance

1. Right after a 201 of `POST /analyses/views`, `POST /code/diagnose` with `{ "language": "sql", "code": "select * from <name>" }` answers no problem about a missing view.
2. Within a minute of the 201 on the sample data, `GET /analyses/views/profile` has an item for the new view, and the items of the other views are the ones it had before (their `profiledAt`, when the profile was kept, does not change because of the create).
3. When the Organization has no kept profile yet (its first view), the create starts the profile as the first question would; the new view is in it when it is ready.
4. If profiling the new view fails, the create still answers 201 and the view is listed; the failure is logged with the view name and the profile is completed by the next full pass.
5. A view made this way is profiled by every later full pass like any other view.

## Constraints

- Forgetting the catalog is per Organization; other Organizations keep theirs.
- Profiling one view uses the same statement and gate (`Analyses:ViewCountsAtATime`) as the full pass; no second way to profile.
- No new timer or background worker.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing `Analyses:DataProfileMinutes` or the catalog's 30 seconds.
- Leaving these views out of the full pass (briefing decision 7).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization id and the ids of the flow; no protected health information, no value read from a resource, no secrets.
- Nothing committed; the report lists the files touched.
