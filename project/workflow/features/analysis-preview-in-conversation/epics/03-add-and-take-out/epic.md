# Epic 03 · Add to analysis and Take it out

Feature: `analysis-preview-in-conversation` · Status: see `state.json`

## Goal

Add to analysis puts the preview at the end of the page as the next version. Take it out makes the version after that, without the part. Both stay in the conversation as history.

## Why this is one testable unit

A person adds, looks at the page and the list of versions, takes it out and looks again.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-preview-in-conversation up
```

Open: `http://localhost:6074`. Ready when: the Home page shows the box to ask something. If the first analysis says there is no data, the sample has not been loaded.

## Scenarios

### S1 · Add

- Given: a preview and the analysis at version 1
- When: the person presses Add to analysis
- Then: the part is at the end of the page with "New in version 2"; the line under the header says Version 2 and "1 new in this version"; the conversation shows "You added the table to the analysis" and a list with "Table <name> added at the end · Take it out" and "Version 2"; the box is gone

### S2 · Take it out

- Given: S1 finished
- When: the person presses Take it out
- Then: the page is Version 3, without the part; the conversation adds "You chose Take it out" and "Took out the table <name> · Version 3"; the earlier row stays, without its link

### S3 · Nothing is lost

- Given: S2 finished
- When: the person opens version 2 from the list of versions
- Then: versions 1, 2 and 3 are listed and version 2 still has the part

### S4 · Asked in words

- Given: an analysis open
- When: the person writes "Add a table of the tests pending most often"
- Then: there is no preview; the part is on the page and the turn ends with its row, with Take it out, and the version

### S5 · Opened again

- Given: any of the above
- When: the person reloads
- Then: everything reads the same

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-add-makes-the-next-version` | L | `01-what-you-did-and-what-changed/02-kept-with-the-conversation`, `02-preview-in-the-answer/01-offer-a-part` | The part goes at the end of the latest page, as one version, with no turn of the Assistant |
| `02-after-add-in-the-conversation` | M | `01-what-you-did-and-what-changed/03-analysis-and-report-lines`, `02-preview-in-the-answer/03-discard`, `03-add-and-take-out/01-add-makes-the-next-version` | Add to analysis works: the tag, the row with Take it out, the version, the mark |
| `03-asked-in-words` | S | `01-what-you-did-and-what-changed/03-analysis-and-report-lines`, `03-add-and-take-out/02-after-add-in-the-conversation` | A part the Assistant adds at once reads like one added from a preview |
| `04-take-it-out` | M | `03-add-and-take-out/02-after-add-in-the-conversation`, `03-add-and-take-out/03-asked-in-words` | The next version without the part, told as history |
