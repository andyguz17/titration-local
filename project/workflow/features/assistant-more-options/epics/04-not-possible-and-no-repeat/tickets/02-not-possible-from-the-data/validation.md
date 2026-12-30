# Validation 02 · Not possible, said after looking at the data

Feature: `assistant-more-options` · Epic: `04-not-possible-and-no-repeat` · Ticket: `02-not-possible-from-the-data`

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
| 1 | Write "group them by the doctor who referred them and by decade of birth" in the field, press "More options" and wait up to 4 minutes until the loader is gone | one of two outcomes. (a) A second page shows and at least one option on it reads "Not possible with your data" with a sentence under it, has a disabled tick box and shows no chart and no number. (b) No page is added and the Assistant's last answer says the data does not say who referred the patients. In neither outcome does any option show numbers per referring doctor |
| 2 | Only for outcome (a): read the Assistant's last answer in the conversation | it says that something could not be drawn and names the doctor who referred, or the referral, as what the data does not have |
| 3 | Only for outcome (a): read the middle button and count the options in view with an enabled tick box (N) | N is 0 and the button is disabled, or the button starts with "Add these N" |
| 4 | Run `pnpm --filter @titration/assistant test -- offer` in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options | exit code 0 and the output lists at least one passed test whose name contains "not possible" |
| 5 | Press Cancel and wait up to 1 minute | the block is gone; the version line reads "Version 1" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
