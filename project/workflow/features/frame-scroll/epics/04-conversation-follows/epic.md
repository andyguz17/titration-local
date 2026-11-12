# Epic 04 · The Conversation follows the newest text

Feature: `frame-scroll` · Status: see `state.json`

## Goal

While the Assistant answers, the Conversation in the dock follows the text as it streams, so the person never has to scroll to see what is being written. Scrolling up pauses the follow (to reread); returning to the bottom resumes it; sending a message always goes to the end. Scrolling the dock never moves the page behind it, and the dock has the only scrollbar on its side of the screen.

## Why this is one testable unit

A person asks a question that takes a long answer, watches the dock keep the newest line in view, scrolls up and sees the view stay, scrolls down and sees it follow again. Observable with the eyes or with the dock body's scroll position.

## Start

Same stack as epic 02 (`start_stack.py` in this folder, the Assistant enabled and `ANTHROPIC_API_KEY` set in the terminal). Open the first analysis, its Editor, then `Ask` in the head to open a Conversation.

## Scenarios

### S1 · The answer stays in view

- Given: an open Conversation in the dock
- When: the person asks `Explain in about twenty paragraphs what this analysis does and what every block contributes.` and waits
- Then: while the answer streams, the newest line stays visible at the bottom of the dock; the person never scrolls; when the answer ends, the end of it is in view; the page behind the dock has not moved.

### S2 · Scrolling up pauses the follow

- Given: the same Conversation, another long question sent
- When: the person scrolls the dock up by a few hundred pixels while the answer streams
- Then: the view stays where they put it while text keeps arriving below; nothing jumps.

### S3 · Returning to the bottom resumes it

- Given: S2 with the answer still streaming
- When: the person scrolls back down to the bottom
- Then: the view follows the newest line again until the answer ends.

### S4 · Sending goes to the end

- Given: a Conversation scrolled up to its first message
- When: the person sends a new question
- Then: the dock scrolls to the end, showing the question and the status line under it.

### S5 · Switching Conversations starts at the end

- Given: two Conversations in the dock's tabs
- When: the person switches tabs or opens one from `All conversations`
- Then: the opened Conversation shows its newest message.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-web-dock-follow` | M | `02-frame-scroll/02-web-frame-height` | The Conversation follows the newest text while at the bottom; pauses when scrolled up; never moves the page |
