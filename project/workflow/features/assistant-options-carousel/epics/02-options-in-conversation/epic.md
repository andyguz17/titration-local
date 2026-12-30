# Epic 02 · The options in the conversation

Feature: `assistant-options-carousel` · Status: see `state.json`

## Goal

The options the Assistant offers are chosen in the conversation: the box is the last thing in it, each option is drawn with the person's data and follows the choices of the analysis, and adding or cancelling works as before. The analysis has no block of options.

## Why this is one testable unit

A person asks an open question in the product and sees the box in the conversation and the analysis untouched.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options-carousel up
```

Open: http://localhost:5374. Ready when: the Start page shows the composer.

## Scenarios

Each scenario is observable from the outside. These are the steps `/manual-validation` walks the person through.

### S1 · Choose in the conversation

- Given: an analysis made by asking ("Make an analysis of the patients by gender, with one sentence and one table")
- When: you send "Show me other ways to compare the genders, as options to choose from", tick two options and press "Add the 2 chosen"
- Then: the box is the last thing in the conversation and the analysis shows no block of options and stays on Version 1 while it waits; after adding, the box is gone, the line "You chose …" names both and the analysis is on Version 2 with them

### S2 · Reload

- Given: the box waiting with one option ticked
- When: you reload the page
- Then: the same options wait and the tick is still there

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-option-drawn-alone` | M | none | One option drawn alone, with the choices of the analysis |
| `02-box-in-conversation` | M | `01-box-parts/02-options-box`, `02-options-in-conversation/01-option-drawn-alone` | The box in the conversation: ticks, answers, composer |
| `03-block-out-of-the-analysis` | M | `02-options-in-conversation/02-box-in-conversation` | The block, the grid and the pages removed |
| `04-check-without-the-block` | L | `02-options-in-conversation/03-block-out-of-the-analysis` | The check of an offer with no block in the page |
