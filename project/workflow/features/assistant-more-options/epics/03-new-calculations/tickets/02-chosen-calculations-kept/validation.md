# Validation 02 · Adding keeps the calculations of what was chosen

Feature: `assistant-more-options` · Epic: `03-new-calculations` · Ticket: `02-chosen-calculations-kept`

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
| 1 | Choose Source, count the calculations (C), choose Visual | the block shows again |
| 2 | Write "show it by decade of birth" in the field, press "More options" and wait up to 4 minutes until options show on the second page | at least one option on it has an enabled tick box |
| 3 | Tick the first option of the second page that has an enabled tick box, note the numbers its drawing shows, press "Add the 1 chosen" and wait up to 3 minutes | the block is gone; the version line reads "Version 2"; the page shows a drawing with the numbers noted |
| 4 | Choose Source and count the calculations | more than C |
| 5 | Run `pnpm --filter @titration/assistant test -- resume-turn` in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options | exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
