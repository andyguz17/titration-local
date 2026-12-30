# Epic 03 · The report's content as blocks

Feature: `report-studio-page` · Status: see `state.json`

## Goal

A report's content is an ordered list of blocks: a part of its analysis, a text (by the person or by the Assistant), a place for text. A new report holds the place "Opening", every part of the analysis and the place "For decision". Moving a block, taking one out and writing a text are each one request to the service, each makes the report's next version, and the version says what changed as data (the action and the title of the block). The report page reads the blocks and looks as it did.

## Why this is one testable unit

Everything is reachable with plain HTTP requests against the service (create a report, read its blocks, move, take out, write text, read the versions) and by opening the report from the Library in the web. No typing in the page, no bar and no Assistant are needed: those are epics 05, 06 and 07.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-studio-page up
```

Open: http://localhost:5974 (the routes of this epic are on http://localhost:5962, and http://localhost:5962/openapi/v1.json lists them). Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5962/library` prints `200`.

## Scenarios

The analysis used below is saved to the Library and its page has four parts with the titles "Summary", "Key numbers", "Share by service" and "By site" (the validation files of the tickets create it with requests).

### S1 · A new report is a list of blocks

- Given: the saved analysis with its four parts
- When: the person creates a report from it and reads it (`GET /reports/pages/{id}`)
- Then: the answer is version "1.0.0" with `blocks`, six entries in this order: a `place` titled "Opening" with the sentence "Write an opening here, or ask the Assistant to write it"; four `part` blocks titled "Summary", "Key numbers", "Share by service", "By site"; a `place` titled "For decision" with the sentence "Write what you want the committee to decide". Every block has an `id`, and no id is used twice

### S2 · Moving a block is a version

- Given: the report of S1
- When: the person moves the block "Share by service" up (`POST …/blocks/{blockId}/move` with `{"direction":"up"}`, answered 200 with the report)
- Then: the report is version "1.1.0", "Share by service" is now before "Key numbers" and nothing else changed place; the newest version's `change` is `{"action":"moved","title":"Share by service"}` and its `madeWith` is "person"; the `change` of "1.0.0" is null. Moving a place for text, the first block up or the last block down answers 409 and the version stays

### S3 · Taking a block out never touches the analysis

- Given: the report of S2
- When: the person takes out the block "By site" (`DELETE …/blocks/{blockId}`)
- Then: the report has five blocks and its next version, with `change` `{"action":"removed","title":"By site"}`; the analysis still has the same version number and its page still has the part "By site". Taking out a place for text answers 409; taking out a text written in a place brings that place back in its position

### S4 · Writing a text in a place

- Given: the report with its place "Opening"
- When: the person writes "The committee asked for this." there (`PUT …/blocks/{blockId}/text`), writes the same text again, then writes an empty text
- Then: the first write makes the next version, the block keeps its id and is now a `text` with `writtenBy` "person", and the `change` is `{"action":"edited","title":"Opening"}`; the same text again answers 200 and makes no version; the empty text makes the next version and the block is the place "Opening" again with its sentence. Writing a text on a `part` block answers 409

### S5 · The page reads the blocks

- Given: the report of S1, in the Library
- When: the person opens it in the web and switches to Source
- Then: Visual shows the title, "Prepared by Maya Okafor", the two dashed lines with their sentences, the four parts in order and the Source line at the end; Source shows the list of blocks with their titles; an earlier version opened with a request (`GET …/versions/1.0.0`) still answers the six blocks it had

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-block-model` | L | `01-parts-with-id-and-title/04-report-references-by-id` | Content as ordered `blocks` per version with the structured `change`; GET returns it; `PUT …/blocks` replaces the whole-text write and `source`; the web draws from it; Source shows the block list |
| `02-change-use-cases` | M | `03-report-content-blocks/01-block-model` | MoveReportBlock, TakeOutReportBlock, WriteReportBlockText with their rules and refusals |
| `03-endpoints` | M | `03-report-content-blocks/02-change-use-cases` | The three HTTP endpoints, OpenAPI, the generated web client, the web service functions |
| `04-places-in-new-report` | S | `03-report-content-blocks/01-block-model` | A new report holds "Opening", every part, "For decision" |
