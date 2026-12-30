# Validation 02 · The block: pages, dots and what is chosen

Feature: `assistant-more-options` · Epic: `02-ask-for-more` · Ticket: `02-ui-pages-and-chosen`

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
| 1 | Look at the block before doing anything | no dots under the options; the middle button reads "Add all"; the field under the foot is empty with the placeholder "None of these? Say what to try: other kinds of chart, other colours, another grouping" and "More options" is disabled |
| 2 | Type three spaces in the field | "More options" is still disabled |
| 3 | Tick the first option, replace the field's text with "show me other kinds of chart", press "More options" and wait up to 3 minutes until new options show | above the heading a line starts with "Options 2 of 2 · you asked “show me other kinds of chart”"; under the options two dots show and the second is the long one; the field still holds the sentence; a line above the buttons reads "1 chosen" followed by the name of the option ticked before |
| 4 | Count the options in view that have an enabled tick box (N) and read the middle button | it reads "Add these N + 1 chosen" |
| 5 | Press the first dot | the first options show, the one ticked before is ticked, the line above the heading starts with "Options 1 of 2 · the first ones" and the first dot is the long one |
| 6 | Press the second dot, tick the first option that can be ticked, and read the primary button and the chosen line | the primary reads "Add the 2 chosen"; the line reads "2 chosen" with two names |
| 7 | Press the small cross beside the first name in the chosen line | the line reads "1 chosen" and the primary reads "Add the 1 chosen" |
| 8 | Run `pnpm --filter @helios/ui test -- options-offer` in /home/andres/Helios/titration/.claude/worktrees/assistant-more-options | exit code 0 |
| 9 | Press Cancel and wait up to 1 minute | the block is gone; the version line reads "Version 1" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
