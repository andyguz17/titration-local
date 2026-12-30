# Validation 02 · The frame draws the block inside the page

Feature: `assistant-options` · Epic: `03-options-in-the-page` · Ticket: `02-frame-draws-options`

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
| 1 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && source /home/andres/Helios/titration/.claude/toolchain/env.sh && pnpm --filter @titration/web test -- artifact-frame` | 0 failed |
| 2 | In that conversation send "Show me other ways to compare the genders" and wait up to 3 minutes | the panel on the right shows, inside the page, a block with a dashed border labelled "The Assistant is waiting for your choice · not in the analysis yet"; the title of the page of the analysis is above the block |
| 3 | Count the options and look at each | 2 to 6 options in two columns; each has a tick box, a bold name, a smaller line and a drawing or table with values |
| 4 | Scroll the panel up to the top and down to the bottom | the page of the analysis is still there above the block; the block is still in its place |
| 5 | `cd /home/andres/Helios/titration/.claude/worktrees/assistant-options && grep -ci 'offer' apps/web/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Press Cancel in the block, then delete the conversation from the list of conversations.
```
