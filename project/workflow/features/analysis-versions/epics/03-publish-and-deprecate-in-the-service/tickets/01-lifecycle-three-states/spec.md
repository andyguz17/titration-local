# Ticket 01 · Lifecycle with three states

Feature: `analysis-versions` · Epic: `03-publish-and-deprecate-in-the-service` · Size: S · Depends on: `01-versions-in-the-service/01-versions-schema-and-save`

## Read first

- `docs/modules/02-analysis/analysis-versions/brief.md` ("Design gaps": lifecycle states; the feature folder's `brief.md` decision 6)
- `AGENTS.md` (rules 1, 2, 3, 4, 11, 13)
- `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Domain/Analyses/AnalysisLifecycle.cs`, `Titration.Domain/Home/Lifecycle.cs`
- `services/titration/Titration.Infrastructure/Analyses/StoredEnums.cs`, `Home/NpgsqlRecentAnalysesReader.cs`
- `services/titration/Titration.Infrastructure/Database/Migrations/004_*.sql` (the CHECK), `005_northgate_sample.sql`
- `services/titration/openapi/` and the tests that enumerate lifecycle values

## Requirement

The analysis lifecycle has exactly three states: `draft`, `published`, `deprecated` (wire values). `validated` and `hook-enabled` are removed from the domain enum, the stored enum mapping, the database CHECK constraint, the Home mapping, the OpenAPI document and the tests. A migration rewrites existing rows: `validated` → `draft`, `hook-enabled` → `published`. The seed's `send-out-results-after-discharge` therefore reads `draft`.

The analysis gains `deprecatedAt` and `deprecatedBy` (null until epic 03 ticket 04 sets them) in the database and the contract. Home's `Lifecycle` keeps whatever Report needs; only the analysis mapping changes.

## Acceptance

1. Given a fresh database, `GET /analyses?folder=pending-at-discharge` lists five analyses whose `lifecycle` is one of `draft`, `published`, `deprecated`; `send-out-results-after-discharge` is `draft`.
2. `GET /analyses/{id}` carries `deprecatedAt: null` and `deprecatedBy: null`.
3. The OpenAPI document's `AnalysisLifecycle` enum lists exactly `draft`, `published`, `deprecated`.
4. Home's recent analyses still answer 200 and show the three states.

## Constraints

- One migration, idempotent, named after the last existing one.
- Edit in place (AGENTS.md rule 4); no parallel enum.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The web badge map (epic 04 ticket 03).
- Publish, deprecate (tickets 03 and 04).

## Definition of done

- Tests for the enum, the mapping, the migration rewrite and the contract pass; the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
