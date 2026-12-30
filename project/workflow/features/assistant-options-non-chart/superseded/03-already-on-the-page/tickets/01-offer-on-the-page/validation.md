# Validation 01 · An option that is already on the page

Feature: `assistant-options-non-chart` · Epic: `03-already-on-the-page` · Ticket: `01-offer-on-the-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: GET http://localhost:5774 answers 200 and GET http://localhost:3600/health answers 200.

## Preconditions

- An analysis with a choice at its top, made through the product: on http://localhost:5774 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table, and at the top of the page a choice to pick the gender" and wait until the panel on the right shows the page with that choice at its top and the version line reads "Version 1" (up to 5 minutes). Use a new conversation for this validation; never reuse one from another ticket.
- Options waiting: in that conversation send "I want to be able to filter this" and wait up to 3 minutes. If the Assistant changed the page instead of offering options (the version line no longer reads "Version 1"), start again with a new conversation and send "Which choices could this page have? Let me choose" as the second message. The precondition holds when the panel shows, inside the page, a block with a dashed border whose label starts with "The Assistant is waiting for your choice".
- The page of the analysis and the block are drawn inside the frame `artifact-frame.html`: read and press them through that frame, never through the main document.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In the browser's network requests, find the last GET to the assistant service (port 3600) whose path ends with `/conversations/<the id in the page address>` and read its JSON (reload the page first if there is none) | the last turn has `status` `waiting` and `waitingFor.kind` `options`; at least one option of `waitingFor.sets[0]` has `onPage` `true`; no option with `onPage` `true` has `source` or `notPossible`; `waitingFor.chosen` holds exactly the ids of the options with `onPage` `true` |
| 2 | Run `pnpm --filter @titration/assistant test -- offer-options resume-turn turn-recorder` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart | exit code 0 and the output lists at least one passed test whose name contains "on the page" |
| 3 | `grep -c 'onPage' docs/decisions/0045-assistant-offers-options-inside-the-analysis.md` | 1 or more |
| 4 | Press "Cancel" in the block and wait up to 1 minute | the block is gone and the version line reads "Version 1" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST <web>/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
