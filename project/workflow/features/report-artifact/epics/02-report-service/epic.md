# Epic 02 · The report in the service

Feature: `report-artifact` · Status: see `state.json`

## Goal

Titration can make a report from an analysis saved to the Library, keep it on the version of the analysis it was made from with the results it read then, give it its own versions one per change, check and resolve every number and figure it points at, save it to the Library where it is a row, say which reports use an analysis, and remove an unsaved report with its Conversation. The earlier `reports` tables, routes, pages and tools are not touched.

## Why this is one testable unit

Everything is reachable with plain HTTP requests (curl or any request tool) against the service: create from a saved analysis, refuse an unsaved one, write text and see the next version, read the resolved numbers, see the report in the Library list and ask which reports use an analysis. No web page or Assistant is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-artifact up
```

Open: http://localhost:5974 (the web is not used by this epic; the routes are on http://localhost:5962, and http://localhost:5962/openapi/v1.json lists them). Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5962/library` prints `200`.

## Scenarios

### S1 · Make a report from a saved analysis

- Given: an analysis saved to the Library, with a calculation that has a result
- When: the person asks the service to create a report from it
- Then: the answer is 201 with no version yet (`version` null) and the analysis's id, title, version and data date; reading the report shows who prepared it and the same analysis reference

### S2 · An analysis not saved is refused

- Given: an analysis that is still a draft in its Conversation
- When: the person asks for a report from it
- Then: the service answers 409 with the code `analysis-not-in-library` and no report exists

### S3 · A change is the next version

- Given: a report that has no text and no version yet
- When: the person writes its text, then writes it again, then once more
- Then: the first write is version "1.0.0", then "1.1.0", "1.2.0"; the list shows all three, newest first, each with its change description; opening "1.0.0" shows the first text; starting from "1.0.0" makes "1.3.0" and loses nothing; saving a report that has no text answers 409 `report-not-written`

### S4 · Numbers come from the report's own copy

- Given: a report whose text says `{{totals.total}}`
- When: the analysis changes afterwards and the person reads the report; then the analysis is deleted and the report is read again
- Then: the number is the one the report was made with, with its calculation name and data date; after the deletion the report is still there and marks the number as coming from a deleted source, with no value; a reference to something the analysis never had is refused with 422 `unknown-reference`

### S5 · Saved, listed and used

- Given: a report with some text
- When: the person saves it to the Library, lists the Library and asks which reports use the analysis
- Then: the Library has a row of kind "report" with its title, origin, version and data date, and the counts include reports; the analysis's used-in list names the report with the analysis version it uses; an analysis no report uses answers an empty list

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-report-model-and-create` | L | `01-design-to-repo/01-fold-proposal-boards` | The report model and storage; create from a saved analysis and read it, with the kept results |
| `02-write-and-versions` | M | `02-report-service/01-report-model-and-create` | Write the text as the next version; list, open and start from versions |
| `03-resolve-references` | M | `02-report-service/01-report-model-and-create` | Check references on write; resolve numbers and figures on read; `sourceDeleted` |
| `04-save-to-library` | M | `02-report-service/02-write-and-versions` | Save to the Library; reports as Library rows, counts, filter, search |
| `05-used-in-query` | S | `02-report-service/01-report-model-and-create` | `GET /analyses/{id}/used-in` |
| `06-delete-with-conversation` | S | `02-report-service/01-report-model-and-create` | Unsaved reports go with their Conversation; deleting an analysis leaves reports readable |
