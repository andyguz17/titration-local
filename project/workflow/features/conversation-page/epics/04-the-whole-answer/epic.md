# Epic 04 · The whole answer

Feature: `conversation-page` · Status: see `state.json`

## Goal

An answer is complete: under the last one there are up to three suggestions that are asked when picked, the things the Assistant names are links that open inside the product, and a message written while the Assistant works waits its turn, with "Send now" to interrupt.

## Why this is one testable unit

Someone asks a question on the conversation page and uses what the answer offers: a suggestion, a link, the composer while it works. All of it is seen in the thread.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversation-page up
```

Open: http://localhost:5474. Ready when: the greeting and the composer show.

## Scenarios

### S1 · Suggestions

- Given: a conversation with an answered question that shows suggestions under "You could ask next"
- When: the person presses the first suggestion
- Then: its text is sent as their next question; the suggestions of the earlier answer are no longer shown; when the new answer ends, its own suggestions (if any) show under it

### S2 · A single fact

- Given: a conversation
- When: the person asks "How many patients do we have?"
- Then: the answer is text with the number, the line under it reads "From your data · as of <date and time> · How this was counted", and nothing else opens

### S3 · Links inside the product

- Given: a conversation
- When: the person asks "Which collectors have the most contaminated blood cultures?" and presses a link in the answer
- Then: the Assistant answers in text that it cannot answer yet, without showing a question with options; the link opens its page in the same tab, inside the frame of the product, and Back returns to the conversation

### S4 · A message while it works

- Given: the Assistant working on a question
- When: the person types "only for women" and sends it, then types "and by age" and sends it
- Then: both show at the end of the thread marked "Waiting", in order, each with "Send now" and a control to remove it; the composer still shows Stop; when the answer under way ends, the first waiting message is sent by itself, then the second after its answer

### S5 · Send now

- Given: the Assistant working and one message waiting
- When: the person presses "Send now"
- Then: the work under way stops (its answer shows the stopped status) and the waiting message is sent at once

### S6 · Remove a waiting message

- Given: the Assistant working and one message waiting
- When: the person removes it
- Then: it leaves the thread and is never sent

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-suggestions-under-the-answer` | S | `01-ui-parts/03-suggestions`, `02-assistant-in-a-conversation/03-suggestions-in-a-turn`, `03-start-and-conversation-page/04-conversation-page` | The web reads `suggestions` from the stream and from a stored turn and shows them under the last answer; a pick asks it |
| `02-links-and-data-date-line` | S | `01-ui-parts/04-in-product-link`, `02-assistant-in-a-conversation/04-prompt-links-and-limits`, `03-start-and-conversation-page/04-conversation-page` | Links in an answer and in the trace go through the product's navigation; the sources line reads "From your data · as of … · How this was counted" |
| `03-queue-and-send-now` | M | `01-ui-parts/06-queued-message`, `03-start-and-conversation-page/04-conversation-page` | Messages sent while the Assistant works wait in order; "Send now" stops and sends; remove; the queue empties itself as answers end |

## Notes for the tickets

- `01-suggestions-under-the-answer`: `assistant.contract.ts` gains the `suggestions` event and the turn field (ADR 0018 amendment written by `02-assistant-in-a-conversation/03-suggestions-in-a-turn`); `assistant.turns.ts` applies it. Shown only under the last turn of the conversation and only when that turn is answered; not while a message waits. A pick calls the same `ask` as the composer.
- `02-links-and-data-date-line`: `AssistantAnswerView` passes the product's navigation to `RichText` (through the shell, which owns `react-router`): an address that starts with `/` navigates in place; anything else opens a new tab. The sources line keeps its in-app links; its words become "From your data · as of <data date>" followed by "How this was counted", which opens the trace. When the turn has no data date the line shows only "How this was counted" if there is a trace, or nothing.
- `03-queue-and-send-now`: the queue is state of the web store per conversation (not persisted; a reload drops it). While a turn of the conversation is running or paused on a client tool, Send adds to the queue instead of sending. Exception that already exists and stays: while the Assistant waits for an answer to its question or a confirmation, typed text is that answer, not a queued message. When a turn ends as answered, the first waiting message is sent; when it ends as stopped by the person's Stop, failed, or paused on a Plan or a question, the queue holds and each waiting message keeps "Send now" (which then just sends it). "Send now" on a later message sends that one and leaves the others waiting in order. Log nothing new on the service.
- Validation: the stack of slot 3 through the browser. A long-running question for the queue steps: "Create an analysis of patients by gender and by age group" (approve its Plan when it shows) or any question that keeps the Assistant working for more than ten seconds; the step says what to do if the answer ends before the second message is sent (ask again). Wording of answers is never checked; structure is (the "Waiting" mark, the order, the stopped status, the address after a link).
