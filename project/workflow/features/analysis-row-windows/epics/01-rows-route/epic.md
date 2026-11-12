# Epic 01 · Rows route

Feature: `analysis-row-windows` · Status: see `state.json`

## Goal

Anyone with the URL of a run's table can ask for a window of its rows (for example rows 200 to 399) and receives exactly those rows with the number of rows the table holds. Nothing else changes yet: the analysis and the run still carry whole tables.

## Why this is one testable unit

It is one new address of the service, verified with `curl` against a table whose rows are known, without the web.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-row-windows up
```

Open: titration `http://localhost:5362`. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Scenarios

### S1 · A window in the middle of a table

- Given: a run of Tests Pending at Discharge whose block 2 produced a table of 5,000 numbered rows.
- When: `GET http://localhost:5362/analyses/tests-pending-at-discharge/runs/<run>/outputs/<name>/rows?offset=200&limit=200` with `X-Organization-Id: northgate-health`.
- Then: 200; `offset` is 200, `storedRows` is 5000, `rows` has 200 entries and the first one starts with 201.

### S2 · Past the end, and a wrong request

- Given: the same run.
- When: `offset=5000`, then `limit=0`, then an output name that does not exist.
- Then: 200 with no rows; 400 with `"code"` and `"correlationId"`; 404 with the same code the CSV download gives for that name.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-read-output-rows` | M | none | The rows route, its option, its validation and its README lines |
