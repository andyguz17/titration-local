# Ticket 07 · Views catalog

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Size: S · Depends on: `01-analyses-service/02-schema-and-seed`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract (`View`, `Column`, `GetViewSampleRows`)
- `services/titration/Titration.Application/Analyses/`, `Titration.Infrastructure/Analyses/`, `Titration.Api/Analyses/AnalysesEndpoints.cs`
- `docs/design/mockups/analysis/Workbook-Editor-Data.dc.html`, `Create-Data.dc.html`

## Requirement

Two queries named after the actions:

- `ListViews` (`GET /analyses/views`) answers `{ items: View[] }` by name: `id`, `name`, `description`, `builtFrom` (for example "Encounter, ServiceRequest and Observation"), `rowCount`, `dataAsOf`, `columns` with `name`, `type`, `meaning` in position order.
- `GetViewSampleRows` (`GET /analyses/views/{id}/sample`) answers `{ columns, rows, totalRows }`: the five seeded rows in position order as arrays aligned with `columns`, `totalRows` the view's `rowCount`; unknown id 404 `view-not-found`.
- Both scoped to the Organization, 503 without the database, in OpenAPI, in the README.

## Acceptance

1. Given the seed, when `ListViews`, then seven items by name: encounters, lab_orders, lab_reports, lab_results, providers, test_catalog, v_pending_at_discharge; `v_pending_at_discharge` has 9 columns, `rowCount` 3917, `dataAsOf` "2026-10-06T04:12:00Z".
2. Given the seed, when `GetViewSampleRows` for `v_pending_at_discharge`, then 9 columns, 5 rows each of 9 values, `totalRows` 3917; `encounter_id` values are pseudonymous ids, no names.
3. Given an unknown id, then 404 `view-not-found`.

## Constraints

- One handler per query; read-only; no join to the analyses tables.
- Sample rows are the only data ever returned; no live query (Explore and `analysis-runs` own that).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The "For your parameters" profile, Break down by this (`analysis-runs`).
- Creating or editing views (Explore).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: endpoint tests for both and the 404.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
