# Epic 04 · More options, asked in the composer

Feature: `assistant-options-carousel` · Status: see `state.json`

## Goal

More options are asked by writing in the composer. The choice goes on: what was ticked is kept, the box leaves while the Assistant works and comes back with every option, and an option the data cannot support is the last one.

## Why this is one testable unit

A person writes a sentence while the box waits and sees one box with the earlier and the new options.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options-carousel up
```

Open: http://localhost:5374. Ready when: the Start page shows the composer.

## Scenarios

Each scenario is observable from the outside. These are the steps `/manual-validation` walks the person through.

### S1 · Ask for more

- Given: options waiting with one ticked
- When: you write "Show me more ways, by age group this time" in the composer
- Then: the box leaves while the Assistant works; it comes back as one box with the earlier options and the new ones, a new one in view, the earlier tick still there, and the head counting all of them

### S2 · Say which one

- Given: options waiting
- When: you write "the first one"
- Then: the box goes and the Assistant adds what it understood, as one version

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-words-continue-the-choice` | L | `02-options-in-conversation/02-box-in-conversation` | Service and contract: what is typed continues the choice, with the ticks |
| `02-box-leaves-and-returns` | M | `04-more-options/01-words-continue-the-choice` | Web: the box leaves, returns with every option |
