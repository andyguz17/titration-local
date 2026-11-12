# Epic 03 · Editor

Feature: `analysis-workbook` · Status: see `state.json`

## Goal

An analysis opens in the Editor as drawn in `Workbook-Editor.dc.html` and its state artboards: the head with the lifecycle badge, the title, the clinical draft count and the four drawn buttons disabled with their hints; the views line; the block list on the left with number, type, title, meta line and the Not in document mark; the selected block on the right without a frame, its stored outputs, its code behind Show code in the one editor; code edits marked "Unsaved changes" and kept while moving inside the analysis; Add to / Remove from document with the band; add a block after, delete with confirmation, move up and down.

## Why this is one testable unit

A person opens the seeded analysis next to the artboards, clicks blocks, opens the code, edits it, switches blocks, takes blocks out of the Document, adds, moves and deletes blocks, and reloads to see what persisted and what did not.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-workbook`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before each command).

```sh
docker run --name titration-pg-validate -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5484:5432 -d postgres:17
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
ConnectionStrings__titration="Host=localhost;Port=5484;Username=postgres;Password=titration;Database=titration" pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Open: http://localhost:5184/analyses, click "Pending at discharge", then "Tests Pending at Discharge", at 1440 × 900 next to `docs/design/mockups/analysis/Workbook-Editor.dc.html`, `Workbook-Editor-State.dc.html`, `Workbook-Editor-Code.dc.html`, `Workbook-Editor-Python.dc.html`, `Workbook-Manual.dc.html`. Ready when: the block list shows nine blocks.

## Scenarios

### S1 · Open the Editor

- Given: the seeded analysis
- When: the person opens it from the library
- Then: the head shows the Published badge, "Tests Pending at Discharge", "1 clinical draft"; Run, Save version, Publish and Ask are present and disabled, each with a hover hint ("Arrives with runs", "Arrives with versions", "Arrives with versions", "Arrives with the Assistant"); the views line reads "Period Jul 1 – Sep 30, 2026 · Service line All · Data as of 2026-10-06 04:12"; the segmented Editor / Document shows Editor pressed; the left list reads Blocks 9 | Data 7 and lists the nine blocks with number, type, title and meta line; block 2 carries "Not in document" at its right edge; block 1 is selected and shows its prose on the right

### S2 · Outputs and code

- Given: S1
- When: the person selects block 2, then 6, then 9, and presses Show code on block 2
- Then: block 2 shows a table of 5 rows with "5 of 3,917 rows" and the source line "Output table · run 2026-10-06 04:20 · v1.2.0 · data as of 2026-10-06 04:12"; block 6 shows a line chart of 13 weeks; block 9 shows four measures as stat tiles; Show code opens the one code editor with the SQL above the result, Run block disabled with "Arrives with runs"

### S3 · Unsaved changes

- Given: block 2's code open
- When: the person types a line, selects block 3, comes back, and then reloads
- Then: after typing, block 2's row reads "Unsaved changes" in amber, the detail flag says "Unsaved changes" and the head shows "Unsaved changes" next to the disabled Save version; coming back shows the edited code; reloading asks the browser's leave prompt and, confirmed, shows the saved code with no marks

### S4 · In and out of the Document

- Given: S1
- When: the person selects block 3 and presses Remove from document, then Add to document
- Then: after the first press the row shows "Not in document" at its right edge and the detail shows the band "Not in document · Add to document"; after the second both disappear; the state survives a reload

### S5 · Add, move, delete

- Given: S1
- When: the person chooses Add block after → Commentary on block 1, presses Move down on the new block, then Delete and confirms
- Then: a block "Untitled commentary" appears at 2 and is selected with an empty prose area; Move down puts it at 3; Delete opens the confirmation "Delete block 3?" with "“Untitled commentary” and its result are removed from this analysis. This cannot be undone.", Cancel and Delete; Delete removes it and the list is back to nine blocks numbered 1 to 9

### S6 · A block that never ran

- Given: the Draft "Pending by Weekday" opened from the library
- When: the person selects its block 1
- Then: the result area reads "Not run yet" with "This block has no result. Running arrives with the engine."; the row's meta line reads "Not run yet"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-route-head-and-store` | M | `02-library/01-service-and-store` | Child routes, the open-analysis store, the head, the views line, the segmented control |
| `02-blocks-and-outputs` | M | `01-route-head-and-store` | The block list, the selected block with its outputs and source line, the empty result area |
| `03-show-code-and-unsaved` | M | `02-blocks-and-outputs` | Show code with the one editor, Unsaved changes, Run block disabled, the leave prompt |
| `04-in-and-out-of-document` | S | `02-blocks-and-outputs`, `01-analyses-service/05-block-commands` | Add to / Remove from document, the band, the row mark |
| `05-add-delete-move` | M | `02-blocks-and-outputs`, `01-analyses-service/05-block-commands` | Add block after, delete with confirmation, move up and down |
