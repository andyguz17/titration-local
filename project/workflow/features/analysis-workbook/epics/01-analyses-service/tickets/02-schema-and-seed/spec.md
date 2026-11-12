# Ticket 02 · Schema and the Northgate seed

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Size: M · Depends on: `01-analyses-service/01-postgres`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0011-postgresql-service-persistence.md`, `docs/decisions/0015-openapi-contract-titration-web.md` (section on samples naming what replaces them)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract (schemas, defaults, the Northgate sample)
- `services/titration/migrations/` (from the previous ticket), `services/titration/Titration.Domain/Home/` (how domain types are written)
- `docs/design/mockups/analysis/Main.dc.html` (library rows), `Workbook-Clinical.dc.html` (block list and the two draft paragraphs), `Workbook-Editor.dc.html` (chart and measures), `Workbook-Editor-Data.dc.html` (view columns and meanings)
- `packages/ui/src/components/chart/chart-spec.ts` (the `ChartSpec` JSON the chart output must satisfy)

## Requirement

The database schema of the Analyses feature and the Northgate sample, both as migrations, plus the Domain types the handlers will share:

- `0001_analyses.sql`: tables `analysis_folders`, `analyses`, `analysis_blocks`, `analysis_block_outputs`, `analysis_views`, `analysis_view_columns`, `analysis_view_sample_rows` and `idempotency_keys` (key, organization, operation, resource id, created at). Every primary key starts with the Organization id (ADR 0011); foreign keys cascade from analysis to blocks to outputs; `analysis_blocks` carries `position`, `type`, `title`, `language`, `code`, `in_document`, `summary`, and the clinical draft columns (`draft_state`, `drafted_by`, `source_document`, `accepted_by`, `accepted_at`, `requested_by`, `requested_at`); `analysis_block_outputs` keeps `kind`, `title`, the payload as `jsonb` (table, chart, measures or prose) and the source facts; `analyses` keeps `title`, `description`, `lifecycle`, `version`, `owner`, `folder_id` (null for Unsorted), `period_start`, `period_end`, `service_line`, `run_at`, `run_version`, `created_at`, `updated_at`; views keep `name`, `description`, `built_from`, `row_count`, `data_as_of`; columns keep `name`, `type`, `meaning`, `position`; sample rows keep `position` and the row as `jsonb`.
- `0002_northgate_sample.sql`: exactly the sample the brief's Contract section lists, for the Organization id the sample context uses. The file header names what replaces it ("replaced by real analyses created by the hospital and real views from Explore"). Chart output of block 6 is a `ChartSpec` that `parseChartSpec` accepts (line, 13 weekly points of the pending rate). Every name is a pseudonym; no PHI.
- Domain types in `Titration.Domain/Analyses/`: `AnalysisId`, `FolderId`, `BlockId`, `ViewId`, `Lifecycle` (reuse Home's if it fits), `BlockType`, `BlockLanguage`, `ClinicalDraftState`, `ServiceLine` with the eight options, and the records `Folder`, `Analysis`, `Block`, `Output`, `ClinicalDraft`, `View`, `Column`. Rules that belong to the domain: positions are 1-based and contiguous; a block of type `commentary` has language `markdown`, `query` has `sql`, `compute` and `measure` have `python`, `chart` has `json`.

## Acceptance

1. Given the service starts against an empty database, when the migrations run, then `schema_migrations` has rows `0001_analyses.sql` and `0002_northgate_sample.sql` and a second start applies nothing more.
2. Given the seed, then `analysis_folders` has 5 rows, `analyses` 11, `analysis_blocks` 9 for `Tests Pending at Discharge`, `analysis_block_outputs` 7 for it (blocks 2, 3, 4, 5, 6, 7, 9 have one each; the commentary blocks 1 and 8 have none, their prose is their `code`), `analysis_views` 7, `analysis_view_sample_rows` 35.
3. Given the seed, then block 1 of `Tests Pending at Discharge` has `draft_state` `needs-review`, `accepted_by` Maya Okafor, `accepted_at` 2026-10-07, and block 2 has `in_document` false.
4. Given the seed, then a full-text search of the two migration files finds no real name pattern beyond the sample people (Maya Okafor, Daniel Reyes) and provider pseudonyms, and no connection string.

## Constraints

- Forward-only migrations; never edit `0001` after it ships; the seed is data, not schema, in its own file.
- The Organization id is the first column of every primary key and every unique index.
- Vocabulary: Organization, data as of, Save version (rule 9) in any text the seed stores.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Handlers, endpoints, OpenAPI changes (next tickets).
- Any second organization.
- Point-of-care Duplicates' stored outputs (pending row 35 stays open).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: a test applies both migrations to a fresh database (Testcontainers is acceptable only if the report says so; otherwise the test reads the SQL files and checks the statements and the seed counts) and a Domain test for the type-to-language rule.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
