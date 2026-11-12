# Ticket 02 · The all-views profile keeps the other views

Feature: `hfs-upgrade-and-view-failures` · Epic: `02-views-survive-a-broken-view` · Size: S · Depends on: `02-views-survive-a-broken-view/01-list-views-availability`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/hfs-upgrade-and-view-failures/brief.md` (decision 3)
- `services/titration/Titration.Application/Analyses/GetDataProfile/GetDataProfileHandler.cs` (the `Unavailable` branches near lines 47-52 and 75-78, `Unprofiled` at 72-87), `GetDataProfile/DataProfileDto.cs`
- The handler of ticket 01 (`Analyses/ListViews/ListViewsHandler.cs`) for the rule and the probe use
- `services/titration/Titration.Tests/Analyses/DataProfileTests.cs` (lines 113, 141, 167), `Analyses/InMemoryDataSource.cs`

## Requirement

`GetDataProfile` (`GET /analyses/views/profile`) profiles every view of the Organization. It already keeps a view whose profile is rejected, as an unprofiled entry with a `problem`. It still answers 503 for everything when one view fails as `Unavailable`. Apply the rule of ticket 01: a per-view `Unavailable` (or `TimedOut`) makes that view an unprofiled entry with a `problem`; the answer is 503 `hfs_unavailable` only when the catalog cannot be listed, or when a per-view `Unavailable` happened and the health probe says HFS is not ready (asked at most once per request).

The `problem` of a view that failed as `Unavailable`, `TimedOut` or `ViewNotAvailable` is the sentence `This view is not available right now.`; a rejected profile keeps the problem text it has today.

## Acceptance

1. With one view whose `$sql-run` answers 500 and HFS healthy, `GET /analyses/views/profile` answers 200; that view has `problem: "This view is not available right now."`; every other view has no `problem` and the figures it has today.
2. With the health probe not ready and a per-view `Unavailable`, the answer is 503 with code `hfs_unavailable`.
3. The response contract does not change: no field added, removed or retyped.
4. One structured warning per unprofiled view, with the Organization, the view name and the failure kind; no row values, no SQL text.

## Constraints

- Share the rule with ticket 01 rather than writing it twice, in the way the workspace already shares code between handlers.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `GetViewProfileHandler` (one view, for an analysis's parameters): it keeps answering an error for a view that cannot be read.
- The `rows` value of an unprofiled view (0 today).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
