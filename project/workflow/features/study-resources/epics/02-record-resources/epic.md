# Epic 02 · The record knows what was made and used

Feature: `study-resources` · Status: see `state.json`

## Goal

After a Conversation in which the Assistant made a view and wrote a calculation, the Study record holds one moment for each thing it did with a view, a calculation, a SQL query or a SQL view: what, which, when, whether it failed and whether it was already there.

## Why this is one testable unit

A person asks the Assistant one thing in the web and reads the moments through the read of the Conversation (epic 03 shows them); until then the tool answers are checked with one call each.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py study-resources up
```

Open: http://localhost:5374/study. Ready when: the page shows the title "Study".

## Scenarios

### S1 · A made view is recorded as made here

- Given: the stack up and the record on
- When: the person asks the Assistant to make a new view and count with an existing one
- Then: `GET http://localhost:3200/study/conversations/<id>` lists the new view with origin `made-here` and the existing view with origin `already-there`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-tools-say-what-they-did` | L | none | The tools say what they made, replaced, reused and read |
| `02-record-resource-moments` | L | `02-record-resources/01-tools-say-what-they-did` | The record keeps a moment for each thing done with a view or a calculation |
