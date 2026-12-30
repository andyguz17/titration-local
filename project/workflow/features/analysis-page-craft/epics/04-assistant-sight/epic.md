# Epic 04 · The Assistant sees its page and the person's reference

Feature: `analysis-page-craft` · Status: see `state.json`

## Goal

The Assistant receives a picture of each revision it writes and the image a person attaches, when its model takes images; nothing of either is stored. It fixes what is broken and leaves looks to the person.

## Why this is one testable unit

A person attaches an image and asks about it; the stack's log shows the count of pictures; the database holds no image.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-page-craft up
```

Open: http://localhost:5774. Ready when: the Start page of Titration shows and a new Conversation can be opened.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line.

### S1 · It sees an attached image

- Given: a PNG on your disk
- When: you attach it in a new Conversation and send `Describe the colours of the attached image in one sentence`
- Then: the answer describes the image

### S2 · It sees its own page

- Given: no playbook installed
- When: you send `How many laboratory reports are there by status, and how did that change by month?` and then run `grep '"assistant.page_check"' /home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/stack.log | tail -1`
- Then: `pictureTiles` is 1 or more

### S3 · It does not polish

- Given: the analysis of the previous scenario is open
- When: you read the trace of that turn
- Then: after a check that passed there is no second write of the page

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-picture-in-write-result` | M | `02-server-page-check/03-assistant-drives-renderer` | The write's result carries a picture of the page |
| `02-attached-image-reaches-assistant` | M | `04-assistant-sight/01-picture-in-write-result` | An image the person attaches reaches the Assistant itself |
| `03-fix-only-broken-guidance` | S | `04-assistant-sight/01-picture-in-write-result`, `03-broken-page-detection/01-measured-drawing-problems` | The Assistant fixes what is broken and never rewrites for looks |
