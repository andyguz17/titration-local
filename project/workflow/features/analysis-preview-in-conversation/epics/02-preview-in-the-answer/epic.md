# Epic 02 · A preview in the answer

Feature: `analysis-preview-in-conversation` · Status: see `state.json`

## Goal

An answer that holds something for the analysis carries a small preview drawn with the real data. The person leaves it or discards it; the analysis does not change.

## Why this is one testable unit

A person asks, sees the box, discards it and reloads. The version on the right proves that nothing changed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-preview-in-conversation up
```

Open: `http://localhost:6074`. Ready when: the Home page shows the box to ask something. If the first analysis says there is no data, the sample has not been loaded.

## Scenarios

### S1 · An answer with a preview

- Given: an analysis open on the right at version 1
- When: the person asks "Which tests are pending most often?"
- Then: under the sentence there is a box with an icon, a name in bold and "Table · not in the analysis yet"; the table with real rows; at the bottom right an eye that is off, a cross and "Add to analysis". The analysis still says Version 1

### S2 · Two previews

- Given: the same analysis
- When: the person asks "Which tests are pending most often, and how many never get a result?"
- Then: when the Assistant offers two things there are two boxes, each with its own buttons, and under the composer "Each preview is added or discarded on its own."

### S3 · Discard

- Given: a preview
- When: the person presses the cross
- Then: the box goes and one small grey line says "Preview discarded"; the analysis still says Version 1

### S4 · Left for later

- Given: a preview neither added nor discarded
- When: the person asks something else and reloads the page
- Then: the preview is still there with its buttons

### S5 · Never a version

- Given: a preview
- When: the person opens the list of versions and the Library
- Then: only version 1 is listed, and nothing of the preview is in the Library

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-offer-a-part` | L | none | The tool, its check, and the part kept with the turn |
| `02-the-preview-box` | M | `02-preview-in-the-answer/01-offer-a-part` | Head, the real part drawn small, the three controls, the line under the composer |
| `03-discard` | S | `02-preview-in-the-answer/02-the-preview-box` | The cross folds the preview to one quiet line, kept on reopening |
