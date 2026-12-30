# Epic 02 · Reports and Analyses pages, no Library

Feature: `library-split-and-assistant-focus` · Status: see `state.json`

## Goal

The menu leads to an Analyses page and a Reports page, each with what its Library tab had, linked to each other; the word Library is gone from the product and from what the Assistant reads.

## Why this is one testable unit

A person verifies it in the browser: the menu, both pages, the links between them, saving, and the Assistant's words.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py library-split-and-assistant-focus up
```

Open: http://localhost:5274. Ready when: the page shows the menu and the composer. Data: load the sample through HIE so HFS has patients (orchestrator step).

## Scenarios

### S1 · Menu

- Given: the web app is open
- When: the person looks at the menu
- Then: it reads New conversation, Search (disabled), Playbooks, Reports, Analyses, Tasks, then Data and Admin; no Library

### S2 · Analyses page

- Given: an analysis saved in a conversation
- When: the person clicks Analyses
- Then: the page lists it by playbook, By date reorders, search finds it, and its name opens it at /analyses/<id>

### S3 · Reports page

- Given: a report made from that analysis
- When: the person clicks Reports
- Then: the report is listed with the analysis it was made from; that name opens the analysis; on Analyses, "1 report" opens Reports searched by the analysis

### S4 · No Library

- Given: a conversation with an analysis on the right
- When: the person saves it and asks the Assistant where it is
- Then: the button reads Save; nothing on screen or in the answer says Library

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-menu-and-routes` | M | none | Menu items and routes for Analyses and Reports |
| `02-analyses-page` | M | `02-reports-and-analyses-pages/01-menu-and-routes` | The Analyses page |
| `03-reports-page` | M | `02-reports-and-analyses-pages/02-analyses-page` | The Reports page and the links between the two |
| `04-library-out-of-web` | M | `02-reports-and-analyses-pages/03-reports-page` | No Library in the web app's words; the button is Save |
| `05-library-out-of-assistant` | M | none | No Library in what the Assistant reads or says |
