# Ticket 01 · The tools say what they made, replaced, reused and read

Feature: `study-resources` · Epic: `02-record-resources` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, section "Contract", part "Tool answers"
- `.agents/skills/backend/SKILL.md`
- `services/mcp/README.md`; `services/mcp/Titration/ViewTools.cs`, `services/mcp/Titration/PageAnalysisTools.cs`, `services/mcp/Hfs/HfsTools.cs`
- `services/titration/README.md`; `services/titration/Titration.Infrastructure/Hfs/HfsViewCatalog.cs`, `Titration.Application/Analyses/CreateView/`
- `docs/decisions/0037-*.md`, `0038-*.md`, `0040-*.md`

## Requirement

The answers of the tools that touch views, SQL views, SQL queries and calculations carry the facts Study needs, as data fields beside what they answer today (see "Tool answers" in the Contract): every listed view says where it came from (`product`, `playbook` with its name, `assistant` with the date) and whether it is a view or a SQL view; `titration_create_view` says which existing view the new one repeats, if any (same FHIR resource and every column of the new one among the other's); `titration_write_calculation` says whether it made the calculation or replaced it; a run of a calculation says whether it worked it out or answered from the stored result, and which views and SQL views it read; `hfs_run_sql` says which views and SQL views of the Organization its SQL names; `titration_install_playbook` lists the views it made and the ones it reused.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `titration_list_views` answers, for each view, `origin` and `kind`; a view seeded with the product says `product`.
2. `titration_create_view` of a view with the same resource and a subset of the columns of an existing one answers `repeats` with that name; otherwise `repeats` is null.
3. `titration_write_calculation` answers `made: true` the first time for a name and `made: false` the second.
4. `titration_run_calculation` twice with the same values answers `fromStoredResult: false` then `true`, both with `reads`.
5. `hfs_run_sql` with `select count(*) from <an existing view>` answers `reads` with that view.

## Constraints

- Fields are added; no existing field changes name or meaning (the Assistant and the web read them).
- No protected health information in logs.
- Organization scoping as the tools have it today.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Anything in the Study record or its reads.
- Changing how the Assistant decides to make or reuse (issue #780, out of scope).

## Definition of done

- `pnpm --filter @titration/mcp test` and the titration service tests are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- READMEs touched by the change are true again (AGENTS.md rule 13).
- Nothing committed; the report lists the files touched.
