# Epic 02 · Fixes

Feature: `playbook-versions-and-fixes` · Status: see `state.json`

## Goal

Two defects are gone. Playbooks opens at once on a second visit: what each playbook needs is checked once and the answers are kept until new data is received or the person presses Check again, and the page shows the list it last had while it reads again. A figure of a report draws when its block in the analysis page is written as a condition or a list, instead of "This piece could not be shown".

## Why this is one testable unit

Both are seen from the outside with no knowledge of the code: the time `GET /playbooks` takes and what the Playbooks page shows on coming back; a report made by the Assistant whose figure draws.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-versions-and-fixes up
```

Open: `http://localhost:5774`.

## Scenarios

### S1 · Playbooks opens at once on a second visit

- Given: the person opened Playbooks once and the list showed
- When: they go to the Library and come back to Playbooks
- Then: the same rows are there at once, with no empty list and no loading lines in between

### S2 · The answers are kept without a time limit

- Given: `GET http://localhost:5762/playbooks` (headers `X-Organization-Id: northgate-health`, `X-User-Id: maya`) was asked once
- When: it is asked again, right away or half an hour later, with no data received in between
- Then: it answers in well under a second with the same states

### S3 · Check again and Install still ask the data

- Given: a playbook on the Playbooks page whose data could not be checked, or `GET /playbooks?fresh=true`
- When: the person presses Check again, or the request is sent
- Then: the data is asked again (the request takes as long as a first one) and the list shows what it found

### S4 · A report's figure draws

- Given: a new conversation
- When: the person asks the Assistant for an analysis with a chart, then for a report with that chart as a figure, and opens the report
- Then: the figure shows the chart, with the line naming the analysis under it; the text "This piece could not be shown" is nowhere in the report

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-requirements-kept` | M | none | Requirement answers kept until a newer receipt or a fresh check, refreshed behind; the Playbooks page keeps its last list while it reads |
| `02-report-figure-block` | M | none | A block written as a condition or a list is found and drawn as a piece, with the page's own styles |
