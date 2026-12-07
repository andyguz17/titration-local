# Epic 08 · Source

Feature: `analysis-artifact` · Status: see `state.json`

## Goal

Whoever wants to can look at how an analysis is made: Source shows its files, the page and each calculation, as code with line numbers. Nothing can be edited there.

## Why this is one testable unit

A person does it in the browser on an open analysis: Source, a file, back to Visual.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-artifact up
```

Open: http://localhost:5474. Ready when: the Start page shows the composer.

## Scenarios

### S1 · Source (S6 of the feature)

- Given: an analysis open
- When: the person picks Source and then a calculation
- Then: they see the page as code with line numbers, then that calculation; nothing can be typed; Visual brings the page back

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-source-view` | S | `05-panel/01-panel-open-close`, `01-page-frame/04-product-parts` | Visual and Source; the files, read-only |
