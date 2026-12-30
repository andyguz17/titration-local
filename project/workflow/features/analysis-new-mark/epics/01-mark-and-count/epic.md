# Epic 01 · The mark and the count

Feature: `analysis-new-mark` · Status: see `state.json`

## Goal

A person who opens an analysis at its latest version sees each part that version brought with a thin accent rule on its left and the tag "New in version N", and the line under the header says "N new in this version"; each click on it goes to the next marked part. No orb, no dots, no bar with "Seen", no button at the foot of the page.

## Why this is one testable unit

It is checked in the browser alone: make an analysis in a Conversation, ask for a change, and look at the page and at the line under its header.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-new-mark up
```

Open: http://localhost:5774. Ready when: the Start page shows.

## Scenarios

### S1 · A version marks what it brought

- Given: a new Conversation; you asked `How many laboratory reports are there by status, and how did that change by month?` and the analysis shows (version 1: nothing is marked and the line under the header has no count)
- When: you ask `Add a table of the ten most common tests at the end` and the answer ends
- Then: the table has a thin accent rule on its left and the tag "New in version 2" above it; the line under the header ends with a small accent dot and "1 new in this version" (or a higher number if more parts differ); no orb, no dots, nothing moves; pointing at the table brings no bar and no "Seen"; there is no button at the foot of the page

### S2 · The count goes to the part

- Given: S1, the page scrolled to its top so the table is out of sight
- When: you click the count on the line under the header
- Then: the page scrolls to the marked part; clicking again goes to the next marked part, or back to the first when there is only one or after the last

### S3 · Only the latest version

- Given: S1
- When: you open the list of versions and pick version 1, then go back to version 2, then reload the page
- Then: on version 1 nothing is marked and the line shows no count; on version 2 the mark and the count are back, the same after the reload

### S4 · The next version

- Given: S1
- When: you ask `Add a sentence at the top saying who should read this` and the answer ends
- Then: the sentence carries "New in version 3"; the table of version 2 carries no rule and no tag

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-marked-part` | M | none | The marked part in `@helios/ui`: rule and tag; orb, dots, bar and foot button retired |
| `02-count-goes-to-part` | M | `01-mark-and-count/01-marked-part` | The count on the line under the header and its click to the next marked part |
| `03-latest-version-only` | S | `01-mark-and-count/02-count-goes-to-part` | Latest version only, also in the playbook studio; the web stops keeping Seen |
