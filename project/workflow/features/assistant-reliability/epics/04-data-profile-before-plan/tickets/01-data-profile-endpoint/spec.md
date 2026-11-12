# Ticket 01 · Data profile endpoint

Feature: `assistant-reliability` · Epic: `04-data-profile-before-plan` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 11, 12, 13, 15)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md`, the views and profile paragraphs under "Analysis runs"
- `services/titration/Titration.Application/Analyses/GetViewProfile/GetViewProfileQuery.cs`, `GetViewProfileHandler.cs`, `ViewProfileDto.cs` (`ProfileColumnDto`, `MostCommonDto`)
- `services/titration/Titration.Application/Analyses/ListViews/ListViewsHandler.cs`, `ViewDto.cs` (`dataAsOf`, row count)
- `services/titration/Titration.Infrastructure/Hfs/HfsViewCatalog.cs`, `HfsAnalysisDataSource.cs`
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (`GET /views`, `GET /{id}/views/{name}/profile`)
- `services/titration/Titration.Tests/Analyses/ViewProfileTests.cs`, `ViewsCatalogTests.cs`
- Issue #82 (ListViews answers `hfs_unavailable` for the whole list when one view's count fails)

## Requirement

`GET /analyses/views/profile` describes every view the Organization has, in one answer, without an analysis and without a period filter:

`{ "items": [ { "id", "name", "meaning", "rows", "dataAsOf", "periodColumn"?: string, "from"?: date, "to"?: date, "columns": [ { "name", "type", "meaning", "filledPercent", "distinct", "mostCommon"?: { "value", "percent" } } ] } ], "profiledAt" }`.

`filledPercent` is the share of rows where the column is not null and not empty text; `distinct` the count of distinct non-empty values; `from` and `to` the minimum and maximum of the period column when the view has one; `rows` the row count; `dataAsOf` as the views list gives it. The profile of one view is computed with one SQL statement on the data source, as the existing view profile does, so the answer costs one statement per view. A view whose profile fails (the data source errors on it) is still listed with `rows` and `columns` from the catalog, `filledPercent` and `distinct` absent and a `problem` string, so one broken view does not hide the others (the lesson of issue #82). A data source that does not answer at all is 503 `hfs_unavailable` as the views list.

The answer is capped: at most 200 columns per view; a column beyond the cap is listed without numbers. One log line `analysis.data_profile` with the Organization, the count of views and of problems, `durationMs`; never values. The README documents the endpoint under the views paragraph. OpenAPI carries `GetDataProfile`.

## Acceptance

1. Given the Northgate data, when the endpoint is called, then 200 with one item per view of `GET /analyses/views`, each with `rows` above 0 and `columns` not empty.
2. Given a view with a date column, then its item has `periodColumn`, `from` and `to` with `from` not after `to`.
3. Given a column that is empty in every row, then `filledPercent` is 0 and `distinct` is 0; given a column that is never empty, `filledPercent` is 100.
4. Given a data source that fails on one view, then that item carries `problem` and the others are complete; the status is 200.
5. Given a data source that does not answer, then 503 `hfs_unavailable`.
6. Given `GET /openapi/v1.json`, then it contains `GetDataProfile`.
7. Given `pnpm --filter @titration/titration test`, then tests cover 1 to 5 with the in-memory data source and the suite is green.

## Constraints

- One query path in the application layer: reuse the profile's SQL building, do not duplicate the column statistics (AGENTS.md rule 3).
- Requires `X-Organization-Id`; no analysis id; read permission as the views list.
- Numbers only in the answer besides the most common value, which is a category text already shown by the existing profile (de-identified data; no row-level values).
- Vocabulary: "data profile" in docs; "view", "column", "filled".

## Out of scope

- Caching the profile (a later concern if it proves slow).
- The MCP tool (ticket 02) and the Assistant's use (ticket 03).
- Changing the per-analysis profile endpoint.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
