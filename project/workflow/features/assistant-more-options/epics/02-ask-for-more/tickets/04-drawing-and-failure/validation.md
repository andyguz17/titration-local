# Validation 04 · While the options are drawn, and when the request fails

Feature: `assistant-more-options` · Epic: `02-ask-for-more` · Ticket: `04-drawing-and-failure`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: GET http://localhost:5774 answers 200 and GET http://localhost:3600/health answers 200.

## Preconditions

- An analysis made through the product: on http://localhost:5774 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table" and wait until the panel on the right shows the page and the version line reads "Version 1" (up to 5 minutes). Use a new conversation for this validation; never reuse one from another ticket.
- Options waiting: in that conversation send "Show me other ways to compare the genders" and wait up to 3 minutes until the panel shows, inside the page, the block with a dashed border labelled "The Assistant is waiting for your choice · not in the analysis yet".
- The page of the analysis and the block are drawn inside the frame `artifact-frame.html`: read and press them through that frame, never through the main document.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Tick the first option, write "show me other kinds of chart" in the field, press "More options" and, in the same browser step, read the block within 2 seconds | two dots show and the second is the long one; an element with role `status` and the accessible name "Drawing more options" shows in the place of the options; the buttons Cancel, the middle button, the primary button and "More options" are disabled and the field is disabled |
| 2 | Wait up to 3 minutes | the loader is gone and options show on the second page; Cancel and "More options" are enabled |
| 3 | Run `pnpm --filter @helios/ui test -- options-offer` and `pnpm --filter @titration/web test -- offer` in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options | both end with exit code 0 |
| 4 | Press Cancel and wait up to 1 minute | the block is gone |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
