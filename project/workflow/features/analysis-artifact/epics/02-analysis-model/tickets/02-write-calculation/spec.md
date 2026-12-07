# Ticket 02 · Write a calculation

Feature: `analysis-artifact` · Epic: `02-analysis-model` · Size: M · Depends on: `02-analysis-model/01-page-analysis-model`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `services/titration/README.md`
- `docs/decisions/0029-analysis-blocks-as-limited-processes.md` and `0031-code-service.md`
- `services/titration/Titration.Application/Code/` (format and diagnose), `Titration.Infrastructure/CodeTools/` (Ruff and sqlparse are pinned there)
- `Titration.Application/Analyses/Data/IAnalysisDataSource.cs` (views and typed parameters bound by name) and how a query block names the views and the parameters it uses

## Requirement

Use cases: **WriteCalculation**, **DeleteCalculation**.

`PUT /analyses/{id}/calculations/{name}` with `{ language, code, parameters, reads }` creates or replaces a calculation of a page analysis and answers 200 with the calculation as stored (its code formatted by the code service) and the analysis' new `revision`.

- `name`: lower-case letters, digits and `_`, starting with a letter, 63 at most; unique in the analysis.
- `language`: `sql` or `python`.
- `parameters`: what it accepts, each `{ name, type }` with `type` `text`, `number` or `date`. In SQL a parameter is used as `:name`.
- `reads`: the names of other calculations of the same analysis whose result it reads (Python only; empty for SQL).

A calculation that must not be stored answers 422 `calculation_rejected` with `problems`, each with `line`, `column` and a `message` a person can read:

- SQL that is not exactly one read query (`SELECT`, or `WITH … SELECT`): any other statement, more than one statement, `ATTACH`, `PRAGMA`. Message: "Only one read query is accepted."
- SQL that reads a view the Organization does not have: "There is no view named X."
- SQL that uses `:x` without declaring `x`, or declares a parameter it never uses.
- Python that does not parse.
- `reads` naming a calculation that does not exist, itself, or one that would close a circle: "X reads Y, which reads X."

`DELETE /analyses/{id}/calculations/{name}` answers 204, or 409 `calculation_in_use` naming the calculations that read it.

Both answer 404 for an unknown analysis and 409 `analysis_is_a_block_analysis` for an analysis that is not a page.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a page analysis and a view of the Organization, when a SQL calculation `select count(*) as n from <view>` is written, then the answer is 200, the code comes back formatted, the analysis' `revision` is one more, and `GET /analyses/{id}` lists it.
2. Given `delete from <view>`, `select 1; select 2`, `pragma table_info(x)` or `attach database 'x' as y`, then each answers 422 `calculation_rejected` with the problem "Only one read query is accepted." and nothing is stored.
3. Given `with t as (select * from <view>) select count(*) as n from t`, then it is accepted.
4. Given SQL with `:service` and no declared parameter, then 422 with a problem naming `service`; with the parameter declared as `text`, then 200.
5. Given a view name the Organization does not have, then 422 with "There is no view named X."
6. Given a name `Bad-Name`, then 400 `invalid_body`.
7. Given a Python calculation that reads `totals`, when `totals` is deleted, then 409 `calculation_in_use` naming the reader; after the reader is deleted, 204.
8. Given a block analysis, then the write answers 409 `analysis_is_a_block_analysis`.

## Constraints

- The read-only rule is checked on the parsed statement, never by searching the text for words.
- A parameter value is never part of the SQL text; values are bound when the calculation is requested (`03-calculation-runs`).
- Formatting and parsing go through the code service that exists (ADR 0031); no second formatter.
- The write is refused whole: a rejected calculation changes nothing, including the `revision`.
- Log the analysis id and the calculation name, never the code.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Executing a calculation (`03-calculation-runs`).
- Whether HFS itself refuses `ATTACH` or `PRAGMA`: tracked as an issue; this door refuses them before they get there.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
