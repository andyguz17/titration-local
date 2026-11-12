# Epic 03 · Delete an analysis by hand from the library

Feature: `analysis-delete` · Status: see `state.json`

## Goal

In the library, the ⋯ menu of a row has Delete. On a published analysis it is disabled and says why. On a draft or a deprecated analysis it opens a box under the row that says what is deleted; confirming removes the analysis and the row disappears. A refusal from the service stays in the box as a sentence.

## Why this is one testable unit

A person does it all in the Analyses page with the mouse: open the menu, read the reason or confirm the box, and see the row go.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-delete up
```

Open: `http://localhost:5374/analyses`. Ready when: the library lists its folders and analyses.

## Scenarios

### S1 · A draft is deleted

- Given: a draft named "Delete me by hand" exists (New analysis in the page, or `curl -s -X POST http://localhost:5362/analyses -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"name":"Delete me by hand"}'`) and the library shows it.
- When: the person opens its ⋯ menu, chooses Delete, and presses Delete in the box that opens under the row.
- Then: the menu shows Move to… and Delete in red. The box is titled "Delete “Delete me by hand”?", ends with "This cannot be undone." and has Cancel and Delete. After confirming, the box closes and the row is no longer in the library, also after reloading the page and when searching for its name.

### S2 · A published analysis says why not

- Given: the sample "Tests Pending at Discharge" is Published.
- When: the person opens its ⋯ menu.
- Then: Delete is shown disabled with "Deprecate it first." under it, and clicking it does nothing.

### S3 · Cancel changes nothing

- Given: the box of S1 is open on a draft.
- When: the person presses Cancel.
- Then: the box closes, the row and its ⋯ are back as before, and the analysis still opens.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-menu-item-reason` | S | `01-design/01-brief-and-artboards` | The menu of `@helios/ui` draws a disabled item with its reason |
| `02-library-delete` | M | `02-service/02-delete-analysis`, `03-by-hand/01-menu-item-reason` | Delete in the row menu, the box under the row, refusals |
| `03-deleted-while-open` | S | `03-by-hand/02-library-delete` | An open analysis that the Assistant deletes lands on the library |
