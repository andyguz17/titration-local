# Epic 02 · Library

Feature: `report-workbook` · Status: see `state.json`

## Goal

Reports in the sidebar opens the library: a status filter, a search and a plain list of the Organization's reports with what each waits for, its status, version, data as of, approver ("—") and when it was updated. With no report it says so and offers New report.

## Why this is one testable unit

A person opens one page and sees the list change with the filter and the search; the empty, loading, error and unavailable states are each one look at the page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py report-workbook up
```

Open: `http://localhost:5574/reports`. Ready when: the page shows the title "Reports".

## Scenarios

Each scenario is observable from the outside. The stack seeds no report and no run: where a scenario needs a run, run the published analysis "Tests Pending at Discharge" once from Analyses › its Runs view and wait until it finishes.

### S1 · No report yet

- Given: a stack whose volumes were just created
- When: the person opens Reports
- Then: "No reports yet" with the New report button; the filter shows All, Draft, In review, Approved, Published; no table

### S2 · Filter and search

- Given: two reports created through New report (epic 03) or the API
- When: the person chooses Draft, then In review, then types part of one title in the search
- Then: Draft shows both; In review shows none and says so; the search leaves only the matching report

### S3 · What a row says

- Given: a new report
- When: the person reads its row
- Then: title, "4 sections empty", the Draft badge, version 1.0.0, data as of of its run, "—" under Approver, and when it was updated

### S4 · Open a report

- Given: a draft in the list
- When: the person selects its row
- Then: the report opens in the Editor

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-web-service-layer` | M | `01-reports-service/04` | Typed service functions, the reports store, routes and permissions |
| `02-library-page` | M | 01 | The library page in every state |
