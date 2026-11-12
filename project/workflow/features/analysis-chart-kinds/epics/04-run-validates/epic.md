# Epic 04 · The run validates every kind

Feature: `analysis-chart-kinds` · Status: see `state.json`

## Goal

A run accepts a well-formed chart of any shape and fails a chart whose data does not fit its kind, with the reasons. A seeded analysis, "Chart kinds sample", holds one chart per shape of data, each fed by the block before it.

## Why this is one testable unit

A person sends requests to the titration service and reads the answers; no page is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-chart-kinds up
```

Open: http://localhost:5262/analyses (with the header `X-Organization-Id: northgate-health`). Ready when: the list contains "Chart kinds sample".

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · The sample analysis runs clean

- Given: the stack is up
- When: you start a run of "Chart kinds sample" with `POST /analyses/<id>/runs` and read it until it ends
- Then: no block has status `failed`; the run has one output per chart block

### S2 · A chart that does not fit its kind fails with reasons

- Given: the sample analysis and the id of its block "Stay length bins"
- When: you try a histogram chart after that block with the start and end fields swapped (`POST /analyses/<id>/blocks/try`)
- Then: status `failed` and a reason that starts with `Chart data cannot be drawn:` naming the row and the field

### S3 · An unknown kind is refused

- Given: the same analysis
- When: you try a chart with `"kind":"pie"`
- Then: status `failed` and a reason that starts with `Chart spec is not valid`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-run-data-rules` | M | `02-catalog-and-spec/02-data-rules-by-shape` | Data rules per shape in the run, same cases as the library |
| `02-sample-analysis` | M | `04-run-validates/01-run-data-rules` | Seeded "Chart kinds sample" with one chart per shape; samples and fixtures updated |
