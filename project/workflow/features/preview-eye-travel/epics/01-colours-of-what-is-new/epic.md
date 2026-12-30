# Epic 01 · The colours of what is new

Feature: `preview-eye-travel` · Status: see `state.json`

## Goal

A preview at full size and a part a version added are recognised by the same three colours, which move very slowly.

## Why this is one testable unit

Both are seen on the page of an analysis, at rest, without looking at any motion between them.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py preview-eye-travel up
```

Open: http://localhost:5274. Ready when: the Start page shows the composer. The Assistant needs its key (`.claude/workflow/README.md`).

## Scenarios

### S1 · The colours

- Given: a preview in a conversation (start a conversation, send "How are we doing on tests pending at discharge?", wait until the page is drawn on the right, then send "Is the share of pending tests going up? Just tell me here."; the answer carries a box that says "not in the analysis yet" (if not, send "Show me that as a chart I could add later."))
- When: you press its eye, look at the frame, and then press Add to analysis
- Then: the dashed frame, its icon and its words are violet, pink and orange and turn very slowly, with air round the figure; once added, the rule on the left of the part has the same colours moving slowly, and the tag "New in version 2" has a soft tint of them

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-preview-frame` | M | none | The frame of a preview and of an option at full size |
| `02-mark-rule` | S | none | The rule of "New in version N" |
