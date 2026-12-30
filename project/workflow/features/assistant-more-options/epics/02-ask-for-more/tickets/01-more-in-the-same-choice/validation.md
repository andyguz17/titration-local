# Validation 01 · More in the same choice

Feature: `assistant-more-options` · Epic: `02-ask-for-more` · Ticket: `01-more-in-the-same-choice`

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
| 1 | In the block tick the first option, write "show me other kinds of chart" in the field under the options, press "More options" and wait up to 3 minutes until new options show | new options show in the block; the version line reads "Version 1" |
| 2 | In the browser's network requests, find the last GET to the assistant service (port 3600) whose path ends with `/conversations/<the id in the page address>` and read its JSON (reload the page first if there is none after step 1) | the last turn has `status` `waiting` and `waitingFor.kind` `options`; `waitingFor.sets` has 2 items; `sets[0].asked` is `null` and `sets[1].asked` is "show me other kinds of chart"; `waitingFor.chosen` has exactly 1 id and it is the id of the first option of `sets[0]` |
| 3 | In that JSON collect the `id` of every option of both sets | no id appears twice |
| 4 | Run `pnpm --filter @titration/assistant test -- resume-turn` in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options | exit code 0 |
| 5 | Press Cancel in the block and wait up to 1 minute | the block is gone and the version line reads "Version 1" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
