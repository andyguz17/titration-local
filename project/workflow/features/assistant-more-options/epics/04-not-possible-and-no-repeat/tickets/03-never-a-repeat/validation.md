# Validation 03 · Never a repeat inside a choice

Feature: `assistant-more-options` · Epic: `04-not-possible-and-no-repeat` · Ticket: `03-never-a-repeat`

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
| 1 | Write down the name of every option of the block | between 2 and 6 names |
| 2 | Write "show me other kinds of chart" in the field, press "More options" and wait up to 4 minutes until the loader is gone | a second page shows, or the Assistant's last answer says it has nothing new |
| 3 | If a second page shows, write down its names and compare them with those of step 1, ignoring capitals and spaces | no name of the second page is in the first list |
| 4 | Run `pnpm --filter @titration/assistant test -- offer-check` in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options | exit code 0 and the output lists at least one passed test whose name contains "repeat" |
| 5 | Press Cancel and wait up to 1 minute | the block is gone |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
