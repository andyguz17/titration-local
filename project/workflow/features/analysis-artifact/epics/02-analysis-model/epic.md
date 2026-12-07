# Epic 02 · An analysis as a page and calculations, kept by the service

Feature: `analysis-artifact` · Status: see `state.json`

## Goal

Titration keeps a new kind of analysis: a page and named calculations, beside the workbook's analyses and without touching them. A calculation and a page are written through a door that refuses what must never be stored: SQL that is not one read query, a page that does not parse, imports the frame does not have, loops and waiting written by hand.

## Why this is one testable unit

Everything is a request to the service on its port and the answer it gives: what is stored comes back on a read, and every refusal has a status and a reason a person can read.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-artifact up
```

Open: titration at http://localhost:5462. Ready when: `GET http://localhost:5462/health` answers 200. Every request carries `X-Organization-Id: northgate-health`, `X-User-Id` and `X-User-Role`.

## Scenarios

### S1 · A page analysis is kept apart

- Given: the stack up
- When: the person creates a page analysis for a conversation and reads it, then lists the analyses of the earlier library, then asks the earlier block endpoints for it
- Then: the read gives `model` `page`, the conversation and where it came from; the earlier list does not show it; a block endpoint answers 409 `analysis_is_a_page`

### S2 · A calculation must be a read

- Given: a page analysis
- When: the person writes a calculation with `select count(*) as n from <a view>` and then one with `delete from <a view>`
- Then: the first is kept and comes back formatted; the second answers 422 with a problem that says only a read query is accepted

### S3 · A page must be clean

- Given: a page analysis
- When: the person writes a page that imports `AnalysisPage` from `@helios/ui/page`, then one with a `while`, then one that imports `lodash`
- Then: the first is kept; the other two answer 422 naming the loop and the import

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-page-analysis-model` | L | none | The stored model, create, read, list by conversation, delete, and the guard on block endpoints |
| `02-write-calculation` | M | `01-page-analysis-model` | Write and remove a calculation; only a read query |
| `03-write-page` | M | `01-page-analysis-model`, `01-page-frame/03-page-scope` | Write the page; checked and formatted by a pinned binary |
