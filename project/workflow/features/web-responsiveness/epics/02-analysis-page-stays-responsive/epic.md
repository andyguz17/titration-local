# Epic 02 · The analysis page stays responsive while the Assistant streams

Feature: `web-responsiveness` · Status: see `state.json`

## Goal

On the Editor of an analysis, a long streamed answer no longer redraws the block list on every text delta, so selecting another block answers at once while the Assistant writes (issue #124, fourth cause).

## Why this is one testable unit

The person verifies it on one page: the Editor of an analysis with the Assistant panel open, clicking a block while an answer streams.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py web-responsiveness up
```

Open: http://localhost:5474/analyses/tests-pending-at-discharge/editor. Ready when: the block list shows nine blocks.

## Scenarios

### S1 · Selecting a block while the answer streams

- Given: the Editor of "Tests Pending at Discharge" with block 2 selected and a new Conversation in the Assistant panel.
- When: the person sends "Write the numbers from 1 to 300, one per line, nothing else." and, once the number 50 is visible, clicks block 5 in the list, then block 7.
- Then: each click opens that block within a second while the numbers keep arriving; the block list does not jump or scroll by itself; the answer ends at 300.

### S2 · The asked block still shows its mark

- Given: the same page, block 3 selected.
- When: the person presses "Ask" on the block and sends "Explain this block in two sentences."
- Then: the block list marks block 3 as the one the Conversation is about, exactly as before this feature, and the Conversation count of the block goes up by one.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-web-block-list-isolation` | S | none | The block list re-renders only when the asked block or the per-block Conversation counts change; ROADMAP line moved |
