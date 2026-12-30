# Epic 04 · Three new fixed rules

Feature: `study-resources` · Status: see `state.json`

## Goal

Study flags by itself, with fixed rules, a view made though the same was already there, something made and never used, and a calculation run again with nothing changed.

## Why this is one testable unit

After one Conversation in the web the reads of Study show the flag.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py study-resources up
```

Open: http://localhost:5374/study. Ready when: the page shows the title "Study".

## Scenarios

### S1 · Made and never used

- Given: a Conversation in which the Assistant made a view and then counted with another
- When: `GET http://localhost:3200/study/conversations/<id>` is read
- Then: its insights hold "Made a view and never used it" and the view has `neverUsed: true`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-three-rules` | M | `03-reads/03-period-resources` | Made what was there, made and never used, ran the same again |
