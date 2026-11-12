# Ticket 03 · The seeded samples are stored formatted

Feature: `code-editor-assist` · Epic: `03-assistant-deliveries-formatted` · Size: S · Depends on: `02-code-service-format/02-format-endpoint`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 15, 19)
- `.agents/skills/backend/SKILL.md` ("Before changing anything", "Shape of a service", ".NET")
- `/home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/brief.md` (decisions 1-20)
- `services/titration/Titration.Infrastructure/Database/Migrations/` (`005_northgate_sample.sql`, `010_tpad_blocks_pandas.sql` and any later migration that seeds block code)
- `services/titration/Titration.Domain/Analyses/BlockDefaults.cs`
- `packages/ui/src/components/chart/chart-spec.ts` (the ChartSpec the default chart code must satisfy)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-chart-kinds/brief.md` "Areas touched" (a parallel feature rewrites the chart samples; keep this ticket's diff to layout)

## Requirement

Every block code the product seeds is stored the way the code service lays it out: run each seeded SQL, Python and chart JSON through `POST /code/format` of the running stack and write the answer into the seed source, changing layout only. Two corrections ride along because a formatted sample must be valid: the seeded SQL that uses `date '2026-07-01'` (not SQLite) is rewritten to the plain string literal SQLite accepts, verified by running the block; and `BlockDefaults` for a chart is a valid ChartSpec v1 (with `schemaVersion` and `kind`) laid out on several lines, and the SQL and Python defaults are laid out as the service returns them. Data is wiped on every deploy at this stage, so seed files are edited in place and no data migration is written.

## Acceptance

1. On a freshly seeded stack, no block of any seeded analysis has a chart `code` on a single line.
2. Sending each seeded block's `code` to `POST /code/format` answers `changed` false.
3. A whole-analysis run of each seeded analysis ends with every block ok, as before.
4. A new Chart block added from the page (Add block after, Chart) opens with a laid-out, schema-valid default spec.

## Constraints

- Layout only, apart from the two corrections named; block ids, titles and results stay.
- If `analysis-chart-kinds` has merged first and regenerated the chart samples, format what is there; do not restore the old samples.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency beyond the ones this spec names without stating it in the report.

## Out of scope

- Any migration that rewrites stored data.
- New sample analyses.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (`pnpm --filter @titration/titration test`, or the workspace's own test script as its `package.json` names it).
- The service builds and its OpenAPI document regenerates; `pnpm --filter @titration/web check` is green when the contract changed.
- Structured logs with ids, no protected health information, no secrets; the code text is never logged.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
