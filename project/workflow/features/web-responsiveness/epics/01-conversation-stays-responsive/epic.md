# Epic 01 · The Conversation stays responsive while a long answer streams

Feature: `web-responsiveness` · Status: see `state.json`

## Goal

While the Assistant streams a long answer (300 or 1,000 numbered lines), the person can still scroll the Conversation, click, and stop the answer. Before this epic the browser drew no frame for a minute or more (issue #124). Nothing visible changes: the answer still appears progressively with its formatting, the Conversation still follows the newest text (Shell brief v17) and Stop still keeps what has arrived.

## Why this is one testable unit

Everything is observed in the Assistant panel on Home with a real answer: the person types one request and tries to scroll and stop while the text arrives.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py web-responsiveness up
```

Open: http://localhost:5474/. Ready when: Home shows and the Assistant panel (button "Ask") has the field "Message to the Assistant".

## Scenarios

### S1 · 300 lines: scroll holds, follow resumes

- Given: a new Conversation in the Assistant panel on http://localhost:5474/.
- When: the person sends "Write the numbers from 1 to 300, one per line, nothing else." and, once the number 50 is visible, scrolls the Conversation up to the start of the answer, waits five seconds, then scrolls back to the end.
- Then: the scroll moves at once; while scrolled up the view stays where the person left it although text keeps arriving; back at the end the Conversation follows the newest numbers again; the answer ends at 300.

### S2 · 1,000 lines: Stop within a second

- Given: a new Conversation.
- When: the person sends "Write the numbers from 1 to 1000, one per line, nothing else." and presses Stop once the number 600 is visible.
- Then: the text stops growing within one second, the turn reads "Stopped", the numbers that had arrived stay, and the Stop button is Send again.

### S3 · Formatting still arrives progressively

- Given: a new Conversation.
- When: the person sends "Write a table of 40 rows with a number and its square, then a SQL code block of 30 lines."
- Then: the table and the code block are drawn with their formatting while they arrive, not only at the end, and the finished code block is coloured.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ui-rich-text-incremental` | M | none | `RichText` reprocesses only the part of the text that changed; a closed code fence is highlighted once |
| `02-web-stream-batching` | M | none | Stream events that arrive together are applied once per frame; Stop stays immediate |
| `03-web-turn-isolation` | S | `01-conversation-stays-responsive/01-ui-rich-text-incremental` | Only the streaming turn re-renders on a text delta |
| `04-web-dock-persist-on-change` | S | `01-conversation-stays-responsive/02-web-stream-batching`, `01-conversation-stays-responsive/03-web-turn-isolation` | The panel state is written to the browser store only when it changes; live check of the epic |
