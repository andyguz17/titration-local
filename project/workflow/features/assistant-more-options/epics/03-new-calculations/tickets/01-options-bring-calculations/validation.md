# Validation 01 · Options bring their own calculations

Feature: `assistant-more-options` · Epic: `03-new-calculations` · Ticket: `01-options-bring-calculations`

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
| 1 | Choose Source in the header, copy the names of the calculations it shows, then choose Visual | the block shows again |
| 2 | Write "show it by decade of birth" in the field, press "More options" and wait up to 4 minutes until the loader is gone | a second page shows with at least one option that has an enabled tick box and a drawing whose labels include a decade (for example "1950s", "1980" or "1980-1989"); the version line reads "Version 1" |
| 3 | Choose Source, read the names of the calculations, then choose Visual | the names are exactly those of step 1 |
| 4 | Run `pnpm --filter @titration/assistant test -- offer` in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options | exit code 0 |
| 5 | Press Cancel and wait up to 1 minute; choose Source | the version line reads "Version 1" and the calculations are exactly those of step 1 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
