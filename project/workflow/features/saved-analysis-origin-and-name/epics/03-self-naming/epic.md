# Epic 03 · The analysis names itself

Feature: `saved-analysis-origin-and-name` · Status: see `state.json`

## Goal

While the Assistant works on an analysis, its name says what the analysis is on its latest version, without the person being asked; no two saved analyses that started from one playbook have the same name; and the name shown is the current one in the header, the Library, the Conversation and a report.

## Why this is one testable unit

A person follows it in a Conversation and in the Library: ask for a change, read the header's title; save two analyses of one playbook, read two names.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py saved-analysis-origin-and-name up
```

Open: http://localhost:5974. Ready when: the Start page shows.

## Scenarios

### S1 · It names itself, siblings differ

- Given: an installed playbook and a Conversation where the Assistant made an analysis from it
- When: the person asks for a change (for example "add the weekly trend"), saves it to the Library, then in a new Conversation asks the playbook's question again and asks for a different change, and saves
- Then: after each change the title in the header says what the analysis now is, not the playbook's question; the Library lists the two under two different names; the row of each Conversation that points at its analysis shows the same name as the header

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-name-an-analysis` | M | none | Name an analysis; who named it |
| `02-sibling-names` | M | `03-self-naming/01-name-an-analysis` | A name a saved sibling has is refused |
| `03-assistant-names` | M | `03-self-naming/02-sibling-names` | The Assistant's tool and skill |
| `04-current-name-everywhere` | M | `03-self-naming/01-name-an-analysis` | The current name in the header, the Conversation and a report |
