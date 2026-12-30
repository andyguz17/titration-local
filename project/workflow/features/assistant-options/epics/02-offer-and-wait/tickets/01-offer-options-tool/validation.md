# Validation 01 · Offer options: the tool and the wait

Feature: `assistant-options` · Epic: `02-offer-and-wait` · Ticket: `01-offer-options-tool`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: GET http://localhost:5774 answers 200 and GET http://localhost:3600/health answers 200.

## Preconditions

- An analysis made through the product: on http://localhost:5774 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table" and wait until the panel on the right shows the page and the version line reads "Version 1" (up to 5 minutes). Use a new conversation for this validation; never reuse one from another ticket.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In that conversation send "Show me other ways to compare the genders" and wait up to 3 minutes | the panel on the right shows, inside the page, a block with a dashed border labelled "The Assistant is waiting for your choice · not in the analysis yet"; the version line reads "Version 1" |
| 2 | Reload the page and wait for the conversation to show | the same block is shown |
| 3 | In the browser's network requests, find the last GET to the assistant service (port 3600) whose path ends with `/conversations/<the id in the page address>` and read its JSON | the last turn has `status` `waiting` and `waitingFor.kind` `options`; `waitingFor.options` has between 2 and 6 items and every item has a non-empty `name` and `bestFor`; `waitingFor.question` is not empty |
| 4 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -c 'offer_options' services/assistant/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
In the web, press Cancel in the block, then delete the conversation from the list of conversations.
```
