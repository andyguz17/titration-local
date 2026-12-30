# Epic 08 · Sources without the chart catalog

Feature: `analysis-page-craft` · Status: see `state.json`

## Goal

The charts of the Sources pages are drawn by components of the library itself, looking as they did; the unused recharts entry is gone.

## Why this is one testable unit

A person opens a Source and a manifest and looks at their charts.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-page-craft up
```

Open: http://localhost:5774. Ready when: the Start page of Titration shows and a new Conversation can be opened.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · The charts are there

- Given: the stack is up with the sample data
- When: you open http://localhost:5774/data/sources and the first Source
- Then: its overview shows its charts with the same series as before, in light and dark

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-sources-own-charts` | M | none | The Sources pages draw their charts without the chart catalog |
| `02-remove-recharts-entry` | S | none | The unused recharts entry leaves the library |
