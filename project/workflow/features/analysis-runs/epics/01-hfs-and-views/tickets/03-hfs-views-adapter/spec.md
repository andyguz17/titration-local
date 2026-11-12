# Ticket 03 · The HFS views adapter

Feature: `analysis-runs` · Epic: `01-hfs-and-views` · Size: L · Depends on: `01-hfs-and-views/02-fhir-load-cli`

## Read first

- `docs/modules/02-analysis/analysis-runs/brief.md` (Contracts and data; States)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-runs/brief.md`, Decisions 1, 2, 7 and the Contract section
- `AGENTS.md` (rules 1, 2, 3, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0005-cqrs-and-clean-boundaries.md`, `0014-titration-service.md` (items 3 and 4), `0015-openapi-contract-titration-web.md`
- `services/titration/Titration.Application/Analyses/` (ListViews, GetViewSampleRows, `IViewReader`, `AnalysisDto`), `Titration.Infrastructure/Analyses/` (the Npgsql readers), `Titration.Domain/Analyses/Analysis.cs` (View), `Titration.Infrastructure/Database/Migrations/004_analyses.sql` and `005_northgate_sample.sql` (the view tables and `analysis_view_reads`), `Titration.Api/Analyses/AnalysesEndpoints.cs`
- `services/titration/Titration.Application/Organizations/` (caller context, clock)
- `F:/Helios/hfs/crates/rest/README.md`, `F:/Helios/hfs/crates/rest/src/handlers/sof/run.rs` (doc comment), `F:/Helios/hfs/crates/rest/tests/sof_sqlquery.rs`; `packages/fhir-load/README.md` (the Library shapes the CLI loads)
- Callers of `IViewReader`, `ListViews`, `GetViewSampleRows` and of the `analysis_view*` tables across `services/titration` and `apps/web` (grep before changing; rule 2)

## Requirement

Views come from HFS, through one Application-owned seam, and the seeded catalog is retired:

- Application interface `IAnalysisDataSource` (folder `Titration.Application/Analyses/Data/`): `ListViews(organization)` → name, description, built-from resource type, columns (name, type, meaning) and the canonical url; `RunSql(organization, sql, parameters, viewNames, maxRows)` → columns and rows, or a failure with a stable reason; `CountRows(organization, viewName, filter)`; `SampleRows(organization, viewName, count)`; `DataAsOf(organization, viewNames)` → the newest `meta.lastUpdated` across the resource types those views read, or null when none. Parameters are typed values bound by name (`:period_start`, `:period_end`, `:service_line`). All calls are Organization-scoped and carry a `CancellationToken`.
- Infrastructure adapter `HfsAnalysisDataSource`: lists ViewDefinitions and `sql-view` Libraries for the Organization (`X-Tenant-ID` = the Organization id from the caller context); runs SQL by submitting an inline `sql-query` Library to `POST /$sql-run` with `depends-on` artifacts for every view named in the SQL (match the known view names as whole words in the SQL text) and typed `parameter` entries, `_format` json, `_limit` = maxRows; sample rows are `select * from <view>` with `_limit`; count is `select count(*)`; columns of a `sql-view` come from a `limit 0` run when the Library carries none. HFS errors map to stable reasons: connection or 5xx → `Data is not available`; 404 or missing dependency → `View <name> is not available`; 422 with an OperationOutcome → the outcome's text, trimmed to one line, no stack. HTTP timeouts follow the `Hfs` options.
- The seeded catalog goes: a forward-only migration `007_views_from_hfs.sql` drops `analysis_view_sample_rows`, `analysis_view_columns` and `analysis_views`, and turns `analysis_view_reads` into `(organization_id, analysis_id, view_name)` carrying the view names the seed used (`v_pending_at_discharge`, `encounters`, …), so a template still says which views an analysis reads. `IViewReader` and the Npgsql view reader are deleted; `ListViews` and `GetViewSampleRows` handlers call the data source; the `CreateAnalysisFromData` command accepts a view name that HFS lists.
- Contract (OpenAPI): `GET /analyses/{id}/views` answers `{ items: [{ name, description, builtFrom, rowCount, dataAsOf, columns: [{ name, type, meaning }] }] }` (`rowCount` is the total rows of the view, `dataAsOf` the adapter's value); `GET /analyses/{id}/views/{name}/sample-rows` answers `{ columns, rows }` with three rows; both answer 503 `{ code: "hfs_unavailable" }` when HFS cannot be reached and 404 `view_not_found` for an unknown name. `ViewDefinition` JSON never appears in a response (the brief hides it).
- Logging (rule 12): one line per HFS call with Organization id, operation, view names, duration and outcome category; never the SQL text nor rows.
- `services/titration/README.md`: the "HFS" section explains the seam, the two adapters (HFS today; none other), the Library submission and the dialect note (block SQL is the dialect HFS executes; today SQLite, single SELECT).

## Acceptance

1. Given the TPAD bundle loaded, when `GET /analyses/tests-pending-at-discharge/views` is read, then 200 with seven items whose names are the seed's, `v_pending_at_discharge` with nine columns in the seed's order, each column's `meaning` equal to the seed's text, `rowCount` between 2,500 and 5,000, `dataAsOf` an instant.
2. Given the same, when `GET …/views/v_pending_at_discharge/sample-rows` is read, then 200 with `rows` of length 3 and `columns` matching.
3. Given an unknown view name, then 404 `view_not_found`.
4. Given HFS stopped, then both endpoints answer 503 `hfs_unavailable` within the configured timeout and the log line says `unavailable`.
5. Given a fresh HFS with nothing loaded, then `GET …/views` answers 200 with `items: []`.
6. Given the migration, then `\dt` shows no `analysis_views`, `analysis_view_columns` or `analysis_view_sample_rows`, and `analysis_view_reads` has a `view_name` column with `v_pending_at_discharge` for `tests-pending-at-discharge`.
7. Given `GET /analyses/tests-pending-at-discharge`, then it still answers 200 and lists the view names the analysis reads.

## Constraints

- Layers point inward: Api → Application → Domain; Infrastructure implements the interface (ADR 0005). No HFS type leaks above Infrastructure; no FHIR SDK unless stated in the report.
- Organization scoped everywhere; the Organization comes from the caller context, never from a header read in Infrastructure.
- The seam must be replaceable: tests of the handlers use an in-memory `IAnalysisDataSource`; a small integration test runs against a real HFS container loaded with the CLI's bundles (requires Docker; fails, never skips, when Docker is missing, like the Transforms tests).
- Vocabulary: view, Organization, data as of (rule 9). "tenant" appears only as the literal header name.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Data segment page (ticket 04); the profile (epic 06); running blocks (epic 02).
- Caching views; point-in-time reads.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; the tests that relied on the seeded catalog are rewritten against the in-memory data source.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
