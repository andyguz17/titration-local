# Epic 05 · The Editor draws and lets a person select

Feature: `analysis-chart-kinds` · Status: see `state.json`

## Goal

In the web, an analysis shows any kind of chart in the Editor, the Document and the run detail, and a person can pick a mark of any chart (a point, a bar, a bin, a box, a cell, a step) and ask the Assistant about it.

## Why this is one testable unit

A person opens "Chart kinds sample" in the browser, sees seven different charts and asks about one mark.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-chart-kinds up
```

Open: http://localhost:5274/analyses. Ready when: the list shows "Chart kinds sample".

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · Seven charts in the Editor and the Document

- Given: "Chart kinds sample" has a finished run
- When: you open it, look at the Editor, then at the Document
- Then: the seven chart blocks each show their chart (area, scatter, histogram, box plot, heatmap, funnel, control) in the app's colours; none reads "could not be drawn"; the Document shows the same seven

### S2 · Ask about a mark that is not a point

- Given: the same analysis, Editor open
- When: you click the cell for Mon at 08 in "Admissions by weekday and hour", then "Ask about …"
- Then: the Assistant opens with a chip naming Mon and 08 and the heading "Ask about this point" with its four starters

### S3 · The existing line chart still works

- Given: "Tests Pending at Discharge" has a finished run (needs the fhir-load data; skip when the stack has none)
- When: you open its Editor
- Then: "Weekly pending rate" is drawn as a line and a point can still be selected

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-editor-document-run` | M | `03-adapter-and-gallery/04-retire-svg-charts`, `04-run-validates/02-sample-analysis` | Editor, Document and run detail draw every kind |
| `02-select-a-mark` | M | `05-editor-draws-and-selects/01-editor-document-run` | Selection of a mark and Ask on every kind |
