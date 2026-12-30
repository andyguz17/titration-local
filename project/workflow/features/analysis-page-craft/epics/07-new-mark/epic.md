# Epic 07 · What differs is always marked

Feature: `analysis-page-craft` · Status: see `state.json`

## Goal

Every block that differs from the previous version carries the mark, whether it is a kit part or the page's own drawing, without the Assistant declaring anything.

## Why this is one testable unit

A person asks for a change and scrolls the page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-page-craft up
```

Open: http://localhost:5774. Ready when: the Start page of Titration shows and a new Conversation can be opened.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · Added and changed blocks are marked

- Given: an analysis at version 1 (ask `How many laboratory reports are there by status, and how did that change by month?`); it shows no mark
- When: you send `Add a small drawing of your own at the end that shows the share of each status, and change the sentence under the title to say who should read this` and scroll the page
- Then: the drawing at the end and the sentence under the title carry the mark; untouched blocks do not

### S2 · Seen is kept

- Given: the marks of the previous scenario
- When: you press Seen on one and reload
- Then: that block has no mark; the other still has it

### S3 · Hover says what changed

- Given: a mark on the page
- When: you hover it
- Then: it shows the sentence of what the version changed

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-block-fingerprints` | M | none | Titration keeps a fingerprint of each block of every version |
| `02-mark-what-differs` | M | `07-new-mark/01-block-fingerprints` | The page marks every block that differs from the previous version |
