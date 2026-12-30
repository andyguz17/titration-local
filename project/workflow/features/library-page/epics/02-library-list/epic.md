# Epic 02 · Library list in the service

Feature: `library-page` · Status: see `state.json`

## Goal

One address of the titration service answers everything the Organization saved to the Library, newest update first, with counts, search and paging, and the Assistant has a tool that reads the same list.

## Why this is one testable unit

A person verifies it with requests: they save an analysis, ask `GET /library` and read the row back.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py library-page up
```

Open: `http://localhost:5862/library` with the header `X-Organization-Id: northgate-health`. Ready when: it answers 200 with `items`.

## Scenarios

### S1 · A saved analysis is listed

- Given: an analysis created, written and saved to the Library (recipe in ticket 01's validation)
- When: `GET http://localhost:5862/library`
- Then: 200; the first item has that analysis's `id`, `kind` "analysis", its `title`, `origin`, `version`, `owner` "Maya Okafor", `updatedAt`; `counts.all` and `counts.analyses` are equal and at least 1

### S2 · A draft is not listed

- Given: an analysis created and written, not saved
- When: `GET http://localhost:5862/library`
- Then: no item has its id

### S3 · Search

- Given: two saved analyses named "LIBMAN alpha" and "LIBMAN beta"
- When: `GET http://localhost:5862/library?q=libman%20alpha`
- Then: exactly one item, "LIBMAN alpha", and `counts.all` is 1

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-list-library` | M | none | `ListLibrary` and `GET /library`: rows and counts |
| `02-search-and-paging` | M | `02-library-list/01-list-library` | `q`, `cursor`, `limit` |
| `03-assistant-list-tool` | S | `02-library-list/02-search-and-paging` | MCP tool `titration_list_library` |
