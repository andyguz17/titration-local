# Epic 03 · What a conversation saved

Feature: `library-split-and-assistant-focus` · Status: see `state.json`

## Goal

On Conversations each row shows what that conversation saved (analyses and reports, by name, each opening it) or "Nothing saved", and the filters Saved something and Nothing saved work over the whole list.

## Why this is one testable unit

A person sees it on the Conversations page after saving in two conversations and not in a third.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py library-split-and-assistant-focus up
```

Open: http://localhost:5274. Ready when: the page shows the menu and the composer. Data: load the sample through HIE so HFS has patients (orchestrator step).

## Scenarios

### S1 · Column

- Given: three conversations: one saved an analysis and made a report, one saved nothing
- When: the person opens Conversations
- Then: the first row lists the analysis and the report by name with their icons; the other reads Nothing saved

### S2 · Opens

- Given: the same rows
- When: the person clicks the analysis name in the cell
- Then: the analysis opens at /analyses/<id>

### S3 · Filters

- Given: the same rows
- When: the person clicks Saved something, then Nothing saved
- Then: only conversations that saved something show, then only the others; the counts are over the whole list

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-saved-by-conversation` | M | none | Titration: saved items of many conversations in one read |
| `02-list-filter-by-ids` | M | none | Assistant: the conversation list can keep or drop a set of ids |
| `03-column-and-filters` | M | `03-what-it-saved/01-saved-by-conversation`, `03-what-it-saved/02-list-filter-by-ids`, `02-reports-and-analyses-pages/03-reports-page` | Conversations: What it saved and its filters |
