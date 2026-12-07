# Epic 01 · A task keeps its passage

Feature: `tasks-page` · Status: see `state.json`

## Goal

A task can keep the words it points at and the name of the part of the report or analysis they are in. The service stores and returns them, and the Assistant's task tools can write and read them. Nothing on a page creates such a task yet; the two features that create a task in place fill these fields later.

## Why this is one testable unit

It is verified through the titration service alone: create a task with a quote and a section, read it back, see the limits refused.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-page up
```

Open: http://localhost:5362/health. Ready when: it answers 200.

## Scenarios

### S1 · A task with a passage

- Given: the stack is up
- When: a task is created through `POST http://localhost:5362/tasks` with a reference that has `quote` and `section`, then read with `GET http://localhost:5362/tasks/<id>`
- Then: the reference comes back with the same `quote` and `section`; a quote over 500 characters is refused with 400 `task-invalid`

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-reference-passage` | L | none | `quote` and `section` on the task reference: stored, validated, in the contract |
| `02-assistant-tools-passage` | S | `01-task-passage/01-reference-passage` | The Assistant's task tools accept and return them |
