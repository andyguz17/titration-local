# Epic 03 · A broken page does not reach the person

Feature: `analysis-page-craft` · Status: see `state.json`

## Goal

A page whose own drawing is empty, has invalid geometry, throws, or reads a field its calculation does not return fails the check, whatever markup it uses; overlap and cut content are warnings.

## Why this is one testable unit

The frame test suite renders fixture pages, one per kind of problem, and the TPAD page; its output names each.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-page-craft up
```

Open: http://localhost:5774. Ready when: the Start page of Titration shows and a new Conversation can be opened.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · Each kind of broken page is caught

- Given: the worktree has its dependencies installed
- When: you run `pnpm --filter @titration/web test:frame`
- Then: the run passes and names `nothing-drawn`, `invalid-geometry`, `zero-size`, `script-error`, `field-not-returned`, `overlapping-text` and `cut-content`

### S2 · A good page of own drawing passes

- Given: the same run
- When: you read its lines about `tests-pending-at-discharge`
- Then: the TPAD page renders with no error

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-measured-drawing-problems` | M | `02-server-page-check/03-assistant-drives-renderer` | The renderer measures what is broken in a page's own drawing |
| `02-fields-read-not-returned` | M | `02-server-page-check/03-assistant-drives-renderer` | Any read of a field the calculation does not return is reported |
