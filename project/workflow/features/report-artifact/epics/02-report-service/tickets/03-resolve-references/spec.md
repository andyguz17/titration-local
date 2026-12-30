# Ticket 03 · Checking and resolving references

Feature: `report-artifact` · Epic: `02-report-service` · Size: M · Depends on: `02-report-service/01-report-model-and-create`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/report-artifact/brief.md` and `docs/modules/03-report/report-artifact/brief.md`
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (point 2: a number is `name.field`)
- `.claude/worktrees/analysis-page-craft` (merged on main before this ticket runs): `Titration.Domain/Analyses/Pages/PageBlock.cs`, `Titration.Application/Analyses/WritePage/PageBlocks.cs` (how the blocks of a page are found), migration `049_page_analysis_block_fingerprints.sql`
- `Titration.Application/Analyses/Calculations/CalculationResultDto.cs` (result shape: columns, rows, rowCount, dataAsOf)
- Tickets 01 and 02 of this epic: the kept copy and the write route

## Requirement

The text is Markdown. Three things in it point at the analysis: `{{name.field}}` (the field of the FIRST row of the kept result of the calculation `name`), `{{name.field#N}}` (row N, counted from 1) and a line `::figure <fingerprint> · title "…"`. The identity of a figure is the fingerprint of a block of the page of the analysis version the report is pinned to: 64 hexadecimal characters, as `analysis-page-craft` stores it per version (the page's `blocks`: fingerprint, line, order). A line `::to-write "…"` marks a section still to be written and is not a reference. A name and a field are letters, digits and underscores.

1. **On write** (`PUT /reports/pages/{id}/text`, and `.../versions/{version}/start` which reuses an earlier text), every number reference and every figure reference is checked against what the report keeps of its pinned analysis version (its kept results and kept blocks, so the check also works after the analysis is deleted). A number reference is unknown when the report keeps no result of a calculation of that name, when the result has no such field, or when `N` is 0 or larger than the rows kept. A figure reference is unknown when its identity is not a fingerprint of a block of the pinned version's page, or the line does not have the form `::figure <identity> · title "…"`. When any is unknown the answer is 422 with `code` "unknown-reference" and a `message` that names each unknown reference exactly as written in the text (for example `totals.nothing`); nothing is written and no version is made. References inside code fences or inline code are not checked.
2. **On read** (`GET /reports/pages/{id}` and `GET .../versions/{version}`), `values` is `{numbers: [...], figures: [...]}` with one entry per distinct reference in that version's text, in order of first appearance:
   - number: `{reference, calculation, field, row, value, dataAsOf, sourceDeleted}`; `reference` is the token without braces (`totals.total`, `totals.total#2`), `row` is the 1-based row, `value` is the value from the report's kept result (number or text as the result holds it), `dataAsOf` is that result's.
   - figure: `{reference, analysisId, analysisVersion, block: {fingerprint, line, order}, pageSource, results, sourceDeleted}`: `reference` is the identity, `pageSource` is the page source of the pinned version and `results` are the kept results the web needs to show that block alone (every kept result of the pinned version, each with `name`, `parameters`, `columns`, `rows`, `rowCount`, `dataAsOf`), read from the report's own copy.
3. **What a version offers**: `GET /reports/pages/{id}` also answers `offers`: `{calculations: [{name, fields: [...]}], blocks: [{fingerprint, line, order}]}`, `fields` being the column names of the kept result of each calculation, and `blocks` EVERY block of the page of the pinned analysis version, in page order (not only the ones that differ). This is what the Assistant and the web may reference.
4. **Nothing moves under the report**: a later analysis version, a later calculation run or changed data never changes `value`, `dataAsOf`, `results` or `offers`. A report pinned to an earlier analysis version offers only what that version offers.
5. **The analysis deleted**: when the analysis no longer exists, every entry of `values` has `sourceDeleted` true and no `value`, `results` or `pageSource` (absent or null); `analysis.deleted` is true (the field ticket 01 gave) and `analysis.id`, `title`, `version` stay as kept. Writing text is still possible and is checked against the kept copy. `offers` keeps answering from the kept copy.
6. The OpenAPI document describes `values`, `offers` and the 422 answer of the write route.

## Acceptance

1. Text `Total {{totals.total}}, south {{totals.total#2}} at {{totals.site#2}}.` written to a report of an analysis whose `totals` result has rows (42, north) and (7, south) answers 200; `GET` shows three numbers with values 42, 7 and "south", `calculation` "totals" and the result's `dataAsOf`.
2. A text with `::figure <fingerprint of a block of the pinned version> · title "Second block"` and `::to-write "Discussion"` is accepted; `values.figures` has one entry with that identity, the analysis id and version, `block.fingerprint`, `block.line`, `block.order`, the page source and the kept results; the `::to-write` line makes no entry.
3. `{{totals.nothing}}`, `{{nope.total}}`, `{{totals.total#3}}`, `{{totals.total#0}}` and `::figure deadbeef · title "x"` each answer 422 `unknown-reference` whose message names the reference; after each the version and the list of versions are unchanged.
4. `GET /reports/pages/{id}` answers `offers.calculations` with `totals` and its fields (`total`, `site`, `n`) and `offers.blocks` with every block of the pinned page (two for the test analysis, each with a 64-character fingerprint, `line`, `order`).
5. After the analysis gets a newer version and its calculation is run again with other data, the report's numbers, `dataAsOf`, figure results and offers are unchanged.
6. A report pinned to an earlier analysis version refuses a figure that only the newer version's page has (422 `unknown-reference`) and still resolves numbers from that version's kept results.
7. After the analysis is deleted, `GET` answers 200 with every `values` entry `sourceDeleted` true and no value; writing text with the same references still answers 200.
8. Another Organization asking gets 404 `report-not-found`.

## Constraints

- AGENTS.md rule 9 vocabulary: Assistant, Conversation, Organization; never "chat", "commit", "mapping", "import", "sync".
- The earlier `reports` tables, `/reports` endpoints, pages and the MCP tools `titration_list_reports`, `titration_get_report`, `titration_list_report_run_outputs` are not changed.
- The figure identity is the fingerprint; a block is never addressed by its line or order alone.
- `values` entries for an earlier report version (`GET .../versions/{version}`) are resolved from the report's one kept copy, which does not change.
- Errors have the shape of the page-analysis routes (`ErrorDto` with `code` and `message`).
- No protected health information in logs: ids, versions and counts only, never titles, text or result values.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Rendering anything (the web draws figures and numbers).
- How the Assistant chooses references.
- Moving a report to a newer analysis version (pending row 235).
- Resolving controls of the page (a report has none; a block reads the kept results as the page's defaults produced them).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- The OpenAPI document is updated for every route this ticket adds or changes.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
