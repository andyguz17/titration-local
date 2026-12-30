# Epic 04 · What the data cannot support, and never a repeat

Feature: `assistant-more-options` · Status: see `state.json`

## Goal

When a request for more asks for something the data does not hold, the option shows faded as not possible with its reason and no drawing, and the Assistant says so; and no option of a later page repeats one already shown.

## Why this is one testable unit

The person asks in the block and reads the options and the conversation.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-more-options up
```

Open: http://localhost:5774. Ready when: the page shows the start of a new conversation.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · The data cannot support one

- Given: an analysis of the patients by gender and options waiting
- When: the person writes "group them by the doctor who referred them and by decade of birth" and presses "More options"
- Then: on the new page an option reads "Not possible with your data" with a sentence that says what the data does not have; it is faded, its tick box is disabled and it has no chart and no number; the Assistant's answer names what it could not draw and why

### S2 · Never counted

- Given: that page in view
- When: the person reads the middle button and presses it
- Then: its number counts only the options with an enabled tick box; after adding, the page of the analysis has nothing about the doctor who referred

### S3 · Never a repeat

- Given: a first page of options and a second one after "show me other kinds of chart"
- When: the person compares the names and the drawings of both pages
- Then: no name of the second page is a name of the first, and no drawing is the same chart of the same thing

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| ``01-ui-option-not-possible`` | S | `02-ask-for-more/02` | The form of an option that is not possible in `@helios/ui` |
| ``02-not-possible-from-the-data`` | M | `03-new-calculations/01`, 01 | The Assistant marks an option as not possible after looking at the data; it is never drawn, ticked or added |
| ``03-never-a-repeat`` | M | `02-ask-for-more/01` | The service refuses a new option that repeats one of the choice |
