# Epic 01 · Design: boards and documents

Feature: `library-split-and-assistant-focus` · Status: see `state.json`

## Goal

The canvas sources and the design documents draw and describe the menu without Library, the Analyses and Reports pages, the reports of one analysis, the What it saved column as built, and the context bubble over the composer.

## Why this is one testable unit

Everything is checked by opening files in the repo and running the artboard check; no running product is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py library-split-and-assistant-focus up
```

Open: http://localhost:5274. Ready when: the page shows the menu and the composer. Data: load the sample through HIE so HFS has patients (orchestrator step).

## Scenarios

### S1 · Menu on every board

- Given: the regenerated boards under `docs/design/mockups/conversation-first/project/`
- When: every board that draws the menu
- Then: shows New conversation, Search (disabled), Playbooks, Reports, Analyses, Tasks, and no board contains the word Library

### S2 · Pages

- Given: the boards Analyses-* and Reports-*
- When: they are opened
- Then: they draw the two pages without tabs, with By playbook / By date, search and every state the Library tabs had

### S3 · Bubble

- Given: the boards with the composer and something open on the right
- When: they are opened
- Then: a bubble "On <name>" sits over the composer input in the accent tint; with nothing open it reads "On the conversation"

### S4 · Documents

- Given: the product map, the Shell and Library briefs, ADR 0013 and 05-pending
- When: they are read
- Then: they describe Analyses and Reports pages and the menu order, with a Decision log row dated 2026-12-21

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-boards` | M | none | Boards for the menu, the two pages and the context bubble |
| `02-docs` | M | `01-design/01-boards` | Design documents: product map, briefs, ADR and pending rows |
