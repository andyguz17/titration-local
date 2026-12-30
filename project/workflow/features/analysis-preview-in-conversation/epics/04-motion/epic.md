# Epic 04 · The preview travels to its place

Feature: `analysis-preview-in-conversation` · Status: see `state.json`

## Goal

Pressing Add to analysis shows where the part went: the preview lifts off the conversation, crosses and settles at the end of the page.

## Why this is one testable unit

A person presses the button and watches; with reduced motion on, nothing moves.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-preview-in-conversation up
```

Open: `http://localhost:6074`. Ready when: the Home page shows the box to ask something. If the first analysis says there is no data, the sample has not been loaded.

## Scenarios

### S1 · The motion

- Given: a preview in view and the analysis beside it
- When: the person presses Add to analysis
- Then: the button gives, a space with a dashed outline opens at the end of the page, the preview lifts, travels growing, settles and becomes the part with its mark; under 3 seconds, once

### S2 · Not again

- Given: S1 finished
- When: the person scrolls and reloads
- Then: nothing moves again

### S3 · Reduced motion

- Given: the system set to reduce motion
- When: the person presses Add to analysis on a preview
- Then: nothing travels; the part is at the end of the page with its mark

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-pull-across` | M | `03-add-and-take-out/02-after-add-in-the-conversation` | The motion of A15, once per press, and none with reduced motion |
