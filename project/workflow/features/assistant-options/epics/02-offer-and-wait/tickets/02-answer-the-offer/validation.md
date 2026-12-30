# Validation 02 · Answer the offer: chosen, cancelled or words

Feature: `assistant-options` · Epic: `02-offer-and-wait` · Ticket: `02-answer-the-offer`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: GET http://localhost:5774 answers 200.

## Preconditions

- An analysis made through the product: on http://localhost:5774 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table" and wait until the panel on the right shows the page and the version line reads "Version 1" (up to 5 minutes). Use a new conversation for this validation; never reuse one from another ticket.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In that conversation send "Show me other ways to compare the genders" and wait up to 3 minutes | the panel on the right shows, inside the page, a block with a dashed border labelled "The Assistant is waiting for your choice · not in the analysis yet" |
| 2 | Type "the first one" in the composer and send it; wait up to 3 minutes for the answer to finish | the dashed block is gone; the version line reads "Version 2" |
| 3 | In the browser's network requests, find the last GET to the assistant service (port 3600) whose path ends with `/conversations/<the id in the page address>` and read its JSON | no turn has `status` `waiting`; the turn that offered has a step whose recorded answer is "the first one" |
| 4 | Send "Show me other ways to compare the genders" again and wait up to 3 minutes | the panel on the right shows, inside the page, a block with a dashed border labelled "The Assistant is waiting for your choice · not in the analysis yet" |
| 5 | Press Cancel in the block and wait up to 1 minute | the block is gone; the version line still reads "Version 2" |
| 6 | In the browser's network requests, find the last GET to the assistant service (port 3600) whose path ends with `/conversations/<the id in the page address>` and read its JSON | no turn has `status` `waiting`; the last offering step's recorded answer is "Cancel" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation from the list of conversations.
```
