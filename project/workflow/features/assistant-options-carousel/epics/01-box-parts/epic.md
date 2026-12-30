# Epic 01 · The parts of the box

Feature: `assistant-options-carousel` · Status: see `state.json`

## Goal

The component library has the parts the box of options is made of: the large option with its eye, the small drawing, the row of an option with nothing to draw, and the box that puts them together, moves between options, ticks them and counts.

## Why this is one testable unit

The parts live in `@helios/ui` and are seen in the finished product as the box in the conversation; their own tests and stories run with no server.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options-carousel up
```

Open: http://localhost:5374. Ready when: the Start page shows the composer.

## Scenarios

Each scenario is observable from the outside. These are the steps `/manual-validation` walks the person through.

### S1 · The box, as the boards draw it

- Given: the stack up and options waiting in a conversation (send "Make an analysis of the patients by gender, with one sentence and one table", then "Show me other ways to compare the genders, as options to choose from")
- When: you look at the box and press Next, a small drawing and the left and right keys
- Then: one option is large and whole, nothing is cut at the sides, every option is small under it four in a row, the one in view is marked and the head counts it ("2 of N"); Previous is dimmed on the first and Next on the last

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-option-large-small-row` | M | none | The large option with the eye, the small drawing, the row |
| `02-options-box` | M | `01-box-parts/01-option-large-small-row` | The box: moving, ticking, counting, rows |
