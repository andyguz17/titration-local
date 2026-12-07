# Validation 02 · The Assistant store serves a page: one conversation per address

Feature: `conversation-page` · Epic: `03-start-and-conversation-page` · Ticket: `02-one-conversation-per-page-store`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: GET http://localhost:5474 answers 200 and GET http://localhost:3300/health answers 200.

## Preconditions

- The browser window is 1440 px wide and the menu is expanded.
- This validation creates its own two conversations (steps 1 and 6). Other validators use the same stack at the same time: nothing here depends on which other conversations exist. Answers of the Assistant are never compared word by word.
- "The composer" is the text box named "Message to the Assistant". "The question" is the person's message shown in the thread. A "status line" is an element with `data-slot="turn-status"` (it reads "Stopped", "Failed · …" or "Not sent · …").

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5474/, type "Store check: how many patients do we have?" in the composer and press Enter. Wait up to 30 s for the address to change | The address is `http://localhost:5474/conversations/<id>` with a non-empty `<id>`, reached before any answer has ended. Note it as ADDRESS-A |
| 2 | Wait up to 120 s for a text that starts with "Worked for" or "Thought for" in the main region | The line appears; the question "Store check: how many patients do we have?" is above it; there is no status line |
| 3 | Reload the page and wait up to 30 s for the question | The address is still ADDRESS-A (the conversation is read again from the Assistant by that id); the question "Store check: how many patients do we have?" and a line starting with "Worked for" or "Thought for" are shown |
| 4 | Open http://localhost:5474/ | The address is `/`; the text "Store check: how many patients do we have?" does not appear in the main region |
| 5 | Open ADDRESS-A and wait up to 30 s for the question | The question "Store check: how many patients do we have?" is shown in the main region |
| 6 | Open http://localhost:5474/, type "Store check: create an analysis of patients by gender and by age group" in the composer and press Enter. Wait up to 30 s for the address to change | The address is `http://localhost:5474/conversations/<id>` with an `<id>` different from the one of ADDRESS-A. Note it as ADDRESS-B |
| 7 | At once, without waiting for the answer, click "Tasks" in the menu | The address becomes `/tasks` and the Tasks page shows |
| 8 | Press the browser's Back (history, not a reload) and wait up to 30 s for the question | The address is ADDRESS-B; the question "Store check: create an analysis of patients by gender and by age group" is shown; there is no status line |
| 9 | Wait up to 120 s for any of: a line starting with "Worked for" or "Thought for", a button "Approve plan", or a line "Waiting for your answer" | One of them appears; there is still no status line |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Conversations cannot be deleted from the product yet; the two created here stay on the slot's volume.

```sh
nothing
```
