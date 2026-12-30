# Epic 03 · The option at full size

Feature: `assistant-options-carousel` · Status: see `state.json`

## Goal

The eye of an option draws it at full size in the analysis, in the place where it would go, and the full size follows the option in view.

## Why this is one testable unit

A person presses the eye in the box and sees the option in the analysis on the right.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options-carousel up
```

Open: http://localhost:5374. Ready when: the Start page shows the composer.

## Scenarios

Each scenario is observable from the outside. These are the steps `/manual-validation` walks the person through.

### S1 · The eye

- Given: options waiting in a conversation
- When: you press the eye of the option in view, then "Next option", then tick "Choose this option" in the analysis
- Then: the analysis shows a dashed block "Option · not in the analysis yet" with that option; it changes to the next option when you move; the tick shows in the box too; the eye again closes the block and the analysis is as it was

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-eye-full-size` | M | `02-options-in-conversation/02-box-in-conversation` | The eye, the block in the analysis, the shared tick |
