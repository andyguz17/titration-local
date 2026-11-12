# Ticket 02 · Titration library and block tools

Feature: `analysis-assistant` · Epic: `02-mcp-tools` · Size: L · Depends on: `02-mcp-tools/01-mcp-foundation`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 2, 5, 8)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/mcp/README.md` and the layout of ticket 01
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (the routes and their request bodies), `Titration.Application/Analyses/` (`AddBlock`, `DeleteBlock`, `MoveBlock`, `SetBlockInDocument`, `CreateAnalysisFromTemplate`, `CreateAnalysisFromData`, `MoveAnalysis`, `SetParameters`, `AnalysisDto.cs`)
- `apps/web/src/services/analyses/index.ts` (the same calls as the web makes them, with `Idempotency-Key`)
- `docs/modules/02-analysis/analysis-workbook/brief.md` ("Behaviour", "Contracts and data")

## Requirement

The library and block tools, one per Titration action, in `LibraryTools` and `BlockTools`.

| Tool | Input | readOnly | `line` |
|---|---|---|---|
| `titration_list_folders` | none | true | "N folders" |
| `titration_create_folder` | `name` | false | "Created folder <name>" |
| `titration_list_analyses` | `folderId` | true | "N analyses in <folder>" |
| `titration_get_analysis` | `analysisId`, `includeCode` (default true), `includeResults` (default false) | true | "Read <name>" |
| `titration_create_analysis_from_template` | the fields of `POST /analyses/from-template` (name, folder, template and whatever the body takes) | false | "Created <name> in <folder>" with `link` to `/analyses/<id>/editor` |
| `titration_create_analysis_from_data` | the fields of `POST /analyses/from-data` | false | same |
| `titration_move_analysis` | `analysisId`, `folderId` | false | "Moved <name> to <folder>" |
| `titration_set_parameters` | `analysisId`, `parameters` (the object `PUT /parameters` takes) | false | "Set parameters of <name>" |
| `titration_add_block` | `analysisId`, `type`, `afterBlockId?`, `viewId?`, `title?`, `code?`, `inDocument?` | false | "Added block N · <title>" with `link` to the Editor |
| `titration_delete_block` | `analysisId`, `blockId` | false | "Deleted block N · <title>" |
| `titration_move_block` | `analysisId`, `blockId`, `direction` (up, down) | false | "Moved block N <direction>" |
| `titration_set_block_in_document` | `analysisId`, `blockId`, `inDocument` | false | "Block N is now in the Document" / "… out of the Document" |

- Inputs are typed from the generated client; descriptions in each tool say in one sentence what the person would do in the page for the same effect ("the same as New analysis in the library").
- `titration_get_analysis` with `includeResults: false` replaces each block's result with `{ rows: N }`, `{ measures: N }` or `{ chart: true }`; with `true` it returns the stored result as the API gives it (pseudonyms only, per `analysis-runs`).
- Write tools send an `Idempotency-Key` generated per call; `data` carries the analysis DTO the API returns (blocks with id, position, type, title, inDocument, status; code when `includeCode`).
- Block numbers in lines are positions (1-based) as the Editor shows them.

## Acceptance

1. Given `tools/list`, when it is read, then the twelve tools above are present with their `readOnlyHint` and titles.
2. Given `tools/call titration_create_analysis_from_template` with a name and the first folder id, when it runs, then `GET /analyses?folder=<id>` on Titration lists the new analysis and the result has `link.path` `/analyses/<newId>/editor`.
3. Given `titration_add_block` with type `sql` and code `select 1 as n` on that analysis, when it runs, then `GET /analyses/<newId>` shows the block last with that code, and the line reads "Added block 2 · <title>".
4. Given `titration_get_analysis` with default inputs on `pending-by-weekday`, when it runs, then every block carries `code` and no block carries result rows; with `includeResults: true`, a block with a stored run carries rows.
5. Given `titration_move_block` with `direction: "up"` on that last block, when it runs, then `GET /analyses/<newId>` shows it one position earlier.
6. Given any write tool called twice with the same input, when the second runs, then it is a new action (new idempotency key) and both succeed; the log has two lines.
7. Given `titration_delete_block` on a block id that does not exist, when it runs, then the tool errors with the API's message, no stack trace.

## Constraints

- No logic in a tool beyond mapping; what Titration refuses (a deprecated analysis, a missing block) comes back as the API's error sentence.
- `line` texts use the vocabulary of the page: Document, block, folder, analysis; never "cell".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Runs, views, versions (ticket 03); clinical draft provenance on `titration_add_block` (ticket 06); approving a clinical draft (never exposed); CSV download (not exposed).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (one test per tool against the fake Titration handler).
- `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
