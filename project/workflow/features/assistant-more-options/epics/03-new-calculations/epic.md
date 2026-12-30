# Epic 03 · Options drawn with what the analysis did not have

Feature: `assistant-more-options` · Status: see `state.json`

## Goal

A request for more that needs a number the analysis never calculated still gets drawn options, with the person's real data; when the person adds one, its calculation becomes part of the analysis, and what was not chosen leaves nothing behind.

## Why this is one testable unit

The person asks in the block, reads the drawings, adds one and looks at the page and at Source: all in the conversation page.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-more-options up
```

Open: http://localhost:5774. Ready when: the page shows the start of a new conversation.

## Scenarios

Each scenario is observable from the outside: a page, an endpoint, a file, a log line. No internals. These are the steps `/manual-validation` walks the person through.

### S1 · Something the analysis did not have

- Given: an analysis of the patients by gender at Version 1 and options waiting
- When: the person writes "show it by decade of birth" and presses "More options"
- Then: new options arrive that show decades of birth with numbers; the version line still reads "Version 1"

### S2 · Only the chosen stays

- Given: those options shown
- When: the person ticks one of them and presses "Add the 1 chosen"
- Then: the version line reads "Version 2", the page shows that drawing with the same numbers, and Source names a calculation for it; nothing of the other options is in Source

### S3 · Cancel leaves nothing

- Given: the same options shown in another conversation
- When: the person presses Cancel
- Then: the version line reads "Version 1" and Source is as before the options

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| ``01-options-bring-calculations`` | L | `02-ask-for-more/01` | An option may carry calculations; they run on the person's data to draw it, without being kept |
| ``02-chosen-calculations-kept`` | M | 01 | Adding keeps the calculations of what was chosen, and only those |
