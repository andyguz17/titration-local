# Epic 02 · Cut tables are flagged

Feature: `analysis-row-windows` · Status: see `state.json`

## Goal

A query block that returns more rows than a table keeps no longer reads as a complete result. The service asks HFS for one row more than the cap; when that row arrives, the stored table is flagged as cut and says its real total is not known. Every table in the service's answers states how many rows it holds, whether it was cut and whether its total is exact.

## Why this is one testable unit

It is visible in the service's answers alone: run a query that produces 100,500 rows and read the analysis and the run with `curl`.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-row-windows up
```

Open: titration `http://localhost:5362`. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Scenarios

### S1 · A query over the limit

- Given: block 2 of Tests Pending at Discharge run with a query that produces 100,500 rows.
- When: the run ends and `GET http://localhost:5362/analyses/tests-pending-at-discharge/runs/<run>` is read.
- Then: the block ended `ok` with `rowCount` 100000; its table says `storedRows` 100000, `truncated` true, `totalRowsKnown` false.

### S2 · A query under the limit

- Given: the same block run with a query that produces 5,000 rows.
- When: the run is read.
- Then: `storedRows` 5000, `totalRows` 5000, `truncated` false, `totalRowsKnown` true.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-detect-and-flag` | M | none | One row more from HFS, the HFS limit variable, the three table fields, the ADR note |
