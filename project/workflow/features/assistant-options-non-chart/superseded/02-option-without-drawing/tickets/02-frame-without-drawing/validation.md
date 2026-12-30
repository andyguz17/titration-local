# Validation 02 · Show an option with nothing to draw

Feature: `assistant-options-non-chart` · Epic: `02-option-without-drawing` · Ticket: `02-frame-without-drawing`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: GET http://localhost:5774 answers 200 and GET http://localhost:3600/health answers 200.

## Preconditions

- An analysis made through the product: on http://localhost:5774 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table" and wait until the panel on the right shows the page and the version line reads "Version 1" (up to 5 minutes). Use a new conversation for this validation; never reuse one from another ticket.
- Options waiting: in that conversation send "What else could this page explain? Let me choose, by name only, nothing drawn" and wait up to 3 minutes until the panel shows, inside the page, a block with a dashed border whose label starts with "The Assistant is waiting for your choice". If the Assistant answered without a block, send "Give them to me as options to tick, with no drawing" once.
- The page of the analysis and the block are drawn inside the frame `artifact-frame.html`: read and press them through that frame, never through the main document.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Read the options of the block | at least two options, each with a tick box, a name and one line; at least one of them holds no chart, no table and no figure, and its box ends right under its line; no option reads "This piece could not be shown"; no tick box is ticked |
| 2 | Read the version line | "Version 1" |
| 3 | Tick the first option that has no drawing, read the primary button, press it and wait up to 3 minutes | before pressing it reads "Add the 1 chosen"; after, the block is gone, the version line reads "Version 2" and the conversation shows "Answered: " followed by the name of that option |
| 4 | Run `pnpm --filter @titration/web test -- offer messages` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart | exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
