# Epic 04 · Choosing makes the next version; a precise request is done as asked

Feature: `assistant-options` · Status: see `state.json`

## Goal

The Assistant knows when to offer options and what to do with the answer: an open request about the analysis on the right gets options drawn with the analysis's own calculations; what the person chooses, and only that, is added at the offered place as one next version with a sentence of what changed; a cancelled offer adds nothing; a precise request is done as asked and never shows options.

## Why this is one testable unit

It is the feature from end to end in the web: ask openly, choose, see the next version; ask precisely, see it done with no options.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-options up
```

Open: http://localhost:5774. Ready when: the Start page shows the composer.

## Scenarios

### S1 · An open question gets options

- Given: an analysis on version 1 open on the right
- When: the person sends "Show me other ways to compare the genders"
- Then: the answer gives a conclusion and says in one sentence that the person chooses; the block of options is in the analysis; the version line reads Version 1

### S2 · Tick and add

- Given: the block shown with two options ticked
- When: the person presses "Add the 2 chosen"
- Then: the analysis shows both in that place and the version line reads Version 2, one version, with a sentence of what was added

### S3 · Add all

- Given: a block of options shown
- When: the person presses Add all
- Then: the analysis shows every option offered, as one next version

### S4 · A precise request

- Given: an analysis open on the right
- When: the person sends "Add a bar chart of the count of patients by gender at the end"
- Then: no block of options appears; the chart is at the end of the page; the version number went up by one; the composer keeps "Ask, or say what to change on the right"

### S5 · The numbers are the person's

- Given: a block of options shown
- When: the person reads the values of an option
- Then: they are the values the analysis's table shows for the same groups

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| ``01-assistant-rule`` | M | `02-offer-and-wait/02-answer-the-offer`, `03-options-in-the-page/03-panel-and-composer` | The rule in the Assistant's knowledge and its checks |
