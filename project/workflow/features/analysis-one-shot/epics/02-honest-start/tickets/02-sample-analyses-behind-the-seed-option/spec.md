# Ticket 02 · Sample analyses behind the seed option

Feature: `analysis-one-shot` · Epic: `02-honest-start` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 11, 12, 13)
- `.agents/skills/backend/SKILL.md` and `.agents/skills/aspire-apphost/SKILL.md`
- `services/titration/README.md`: the migrations paragraph (`005` "always applied", `006`, `008`–`012`), the `ProductDatabase__SeedSamples` paragraph (inserts missing definitions, refreshes sample definitions, never changes non-sample rows, disabling deletes nothing), the persistence test paragraph
- `services/titration/Titration.Infrastructure/Database/Migrations/005_northgate_sample.sql`, `006_sample_outputs_have_no_version.sql`, `009_query_blocks_dialect.sql`, `010_tpad_blocks_pandas.sql`, `011_tpad_headline_measures.sql`, `012_analysis_versions.sql` (the parts that seed the sample)
- The initialization code that applies `SeedSamples` (grep `SeedSamples` under `services/titration`)
- `apphost/apphost.cs` (how `Assistant:Enabled` is read and how `ProductDatabase__SeedSamples` is passed today) and `apphost/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-one-shot/brief.md` (decision 3)

## Requirement

The fictional Northgate analyses sample (folders, analyses, blocks, runs, versions that the migrations insert today) follows the existing `ProductDatabase__SeedSamples` option, like the Sources sample definitions already do:

- With the option off (the default of `appsettings.json`), a fresh database ends initialization with no analysis, no run, no version, and only the default folder Unsorted. An existing database that already holds the sample is not changed by this ticket (disabling deletes nothing, as the README states).
- With the option on, the same sample as today is present after initialization: the same folders, analyses, blocks with their current code and versions (main never seeded runs: they come from the weekly scan or a manual run), so every existing validation that relies on it still works.
- Migrations stay forward-only and keep their numbers; how the sample moves from "always applied" to "applied with the option" is the implementer's call within the README's rules (a new numbered migration plus seeding in the initialization step is the expected shape).
- Aspire: `Titration:SeedSamples` is read like `Assistant:Enabled`, defaults to **false**, and is passed as `ProductDatabase__SeedSamples`; `aspire run -- --Titration:SeedSamples=true` (or `Titration__SeedSamples=true`) turns the whole sample on. The apphost README documents it next to `Assistant:Enabled`. Note that this changes the Aspire default for the Sources sample too; the README says so in one line.
- The titration README's migrations and `SeedSamples` paragraphs are updated.

## Acceptance

1. Given a fresh database and `ProductDatabase__SeedSamples=false`, when the service has initialized, then `GET /analyses/folders` answers only Unsorted and `GET /analyses?folder=unsorted` answers `{ "items": [] }`.
2. Given a fresh database and `ProductDatabase__SeedSamples=true`, when the service has initialized, then `GET /analyses/folders` lists the Northgate sample folders and the Tests Pending at Discharge sample analysis is listed with its versions as today (no runs are seeded, on main either).
3. Given `cd apphost && aspire run` with no option, then titration receives `ProductDatabase__SeedSamples=false`; with `-- --Titration:SeedSamples=true` it receives `true`.
4. The persistence test (Docker) and `pnpm --filter @titration/titration test` are green, including a case for each of 1 and 2.

## Constraints

- Every table keeps `organization_id` first; migrations are never renumbered or edited after applied; corrections are new migrations.
- The sample is the fictional Northgate Health only; no other names.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The HFS data (loaded by `packages/fhir-load`), which stays as it is.
- Templates (ticket 01) and the web (ticket 03).
- Deleting the sample from databases that already have it.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration test` is green; the apphost builds (`dotnet build` in `apphost/`).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
