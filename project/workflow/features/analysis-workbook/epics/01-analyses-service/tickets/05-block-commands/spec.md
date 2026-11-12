# Ticket 05 · Block commands

Feature: `analysis-workbook` · Epic: `01-analyses-service` · Size: M · Depends on: `01-analyses-service/04-analysis-read-and-create`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0005-cqrs-clean-boundaries.md`, `docs/decisions/0014-titration-service.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-workbook/brief.md`, section Contract (block defaults by type, `viewId`)
- `services/titration/Titration.Application/Analyses/`, `Titration.Infrastructure/Analyses/`, `Titration.Api/Analyses/AnalysesEndpoints.cs`, `Titration.Domain/Analyses/`
- `docs/design/mockups/analysis/Workbook-Editor-State.dc.html` (blocks out of the Document)

## Requirement

Four commands on the blocks of an analysis, each a handler named after the action, each answering the whole `Analysis` renumbered so the web replaces its copy:

- `AddBlock` (`POST /analyses/{id}/blocks`, requires `Idempotency-Key`): `{ type, afterBlockId, viewId? }`. Inserts after `afterBlockId` (null: at position 1) a block of `type` with the title "Untitled <type>" (for example "Untitled query"), the language of its type, the default code of the Contract, `inDocument` true for commentary, chart and measure, false for query and compute (a query or compute starts out of the Document as the drawn new-block state), `summary` null, no outputs. With `viewId` the type must be `query` (else 400 "Query this view adds a query block"), the title is "<view name> as a table", the code `select *\nfrom <view>\nlimit 100`, `inDocument` false, one table output with the view's sample rows, `summary` "<n> sample rows", `source` as in from-data. Unknown `afterBlockId` 404 `block-not-found`; unknown view 404 `view-not-found`; unknown type 400 "Block type not available". Bumps the analysis `updatedAt`.
- `DeleteBlock` (`DELETE /analyses/{id}/blocks/{blockId}`): removes the block and its outputs, renumbers; the last block of an analysis can be deleted (an empty analysis is the drawn Empty draft). 404s as above.
- `MoveBlock` (`POST .../move` `{ direction }`): swaps with the neighbour; `up` at position 1 or `down` at the last position is a no-op 200; `direction` outside `up` and `down` is 400 `validation-failed`.
- `SetBlockInDocument` (`POST .../document` `{ inDocument }`): sets the flag; same value again is a no-op 200.
- Every command is scoped to the Organization, bumps `updatedAt` when it changes something, and logs one structured line with analysis id, block id and action.
- OpenAPI operations and README updated.

## Acceptance

1. Given the TPAD analysis, when `AddBlock` `{ "type": "commentary", "afterBlockId": "<block 1>" }`, then 201 with 10 blocks, the new one at position 2 titled "Untitled commentary", `language` markdown, `code` "", `inDocument` true, and the former block 2 now at position 3; the same key again answers 200 with the same block id at position 2.
2. Given that, when `MoveBlock` down on it, then it is at position 3 and the query is back at 2; `up` twice leaves it at position 1; `up` again is a 200 no-op.
3. Given that, when `SetBlockInDocument` `{ "inDocument": false }` on it, then its `inDocument` is false; `DeleteBlock` on it answers 200 with 9 blocks numbered 1 to 9 and the seeded order restored.
4. Given `AddBlock` `{ "type": "query", "afterBlockId": null, "viewId": "providers" }`, then the new block 1 is titled "providers as a table", out of the Document, with a 5-row table output and `summary` "5 sample rows".
5. Given `AddBlock` with `viewId` and type `chart`, then 400 "Query this view adds a query block"; with an unknown `afterBlockId`, 404 `block-not-found`; with `type` "video", 400 "Block type not available".

## Constraints

- One handler per action; handlers never call each other; the renumbering rule lives in the Domain.
- Idempotency only on `AddBlock` (it creates); the other three are naturally repeatable.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Editing a block's code or title through the API (code edits are not saved in this feature; titles arrive with versions).
- Running a block; outputs beyond the sample-rows table.
- Any web change.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: Domain tests for insert, move and renumber; handler tests for defaults by type and the `viewId` path; endpoint tests for the codes.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
