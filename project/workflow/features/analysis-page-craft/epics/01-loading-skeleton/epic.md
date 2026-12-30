# Epic 01 · The loading skeleton moves

Feature: `analysis-page-craft` · Status: see `state.json`

## Goal

While an analysis loads, its grey bars shimmer as the artboard draws them, and stand still for a person who asked for reduced motion.

## Why this is one testable unit

A person opens an analysis and looks at it while it loads; nothing but the page is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-page-craft up
```

Open: http://localhost:5774. Ready when: the Start page of Titration shows and a new Conversation can be opened.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · The skeleton shimmers

- Given: an analysis exists in a Conversation (ask `How many laboratory reports are there by status, and how did that change by month?`)
- When: you reload the page and look at the panel while the numbers load
- Then: the grey bars show a light moving across them until the content replaces them

### S2 · Reduced motion stops it

- Given: the operating system or browser is set to reduce motion
- When: you reload the same page
- Then: the grey bars are still, and the content replaces them as before

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-skeleton-shimmer` | S | none | The loading skeleton moves as the artboard draws it |
