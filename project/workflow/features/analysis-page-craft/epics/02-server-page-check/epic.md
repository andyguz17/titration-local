# Epic 02 · Each revision is checked on the server

Feature: `analysis-page-craft` · Status: see `state.json`

## Goal

The Assistant's pages are rendered and checked by a browser on the server. A turn no longer depends on the person's tab, and the check takes no longer than before.

## Why this is one testable unit

A person asks a question, closes the tab and comes back: the answer and its analysis are there. The duration of each check is a line in the stack's log.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-page-craft up
```

Open: http://localhost:5774. Ready when: the Start page of Titration shows and a new Conversation can be opened.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · The turn does not need the tab

- Given: the stack is up and no playbook is installed
- When: you send `Which tests are repeated most often during a stay?` in a new Conversation, close the tab at once, wait 6 minutes and open the Conversation again
- Then: the answer is complete and the analysis opens and shows

### S2 · A failing revision is never shown

- Given: an analysis is open in a Conversation
- When: you ask for a change and watch the panel while the Assistant works
- Then: the earlier page stays until the new version appears; "Checking the page…" shows in the trace

### S3 · No slower than before

- Given: `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/baseline.md` holds the earlier median
- When: you run `grep '"assistant.page_check"' /home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/stack.log | tail -5`
- Then: each line has `durationMs`; their median is not above the baseline

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-adr-server-page-check` | S | none | Decision records for the server page check and free pages |
| `02-renderer-container` | M | `02-server-page-check/01-adr-server-page-check` | The renderer container in the stack and in the deploy |
| `03-assistant-drives-renderer` | L | `02-server-page-check/02-renderer-container` | The assistant service checks each revision in the renderer |
| `04-panel-shows-passed-revision` | M | `02-server-page-check/03-assistant-drives-renderer` | The panel shows the revision that passed, told by the server |
| `05-check-timing` | S | `02-server-page-check/03-assistant-drives-renderer` | The duration of each page check is measured and no slower than before |
