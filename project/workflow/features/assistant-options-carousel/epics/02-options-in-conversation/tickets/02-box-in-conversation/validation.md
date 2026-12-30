# Validation 02 · The box in the conversation

Feature: `assistant-options-carousel` · Epic: `02-options-in-conversation` · Ticket: `02-box-in-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: GET http://localhost:5374 answers 200 and GET http://localhost:3200/health answers 200.

## Preconditions

- MANDATORY: never call any `mcp__playwright__*` tool. Drive your own browser with a Playwright script of your own (the `playwright` package of `packages/ui/node_modules`, Chromium of `~/.cache/ms-playwright`), one short script per step, each under 100 seconds.
- Never close the page while the Assistant is working: wait until the turn has ended (the work line reads "Worked for …") or a box waits.
- The box of options is in the main document. Each drawing, and the page of the analysis in the panel on the right, is inside a frame `artifact-frame.html`: read and press what is inside them through the frames.
- The Assistant's sentences, the names of its options and how many it offers are its own. Never judge them. Where a step names two outcomes, follow the one that happens; both pass.
- An analysis made through the product: on http://localhost:5374 start a new conversation, send "Make an analysis of the patients by gender, with one sentence and one table" and wait until the panel on the right shows the page and the version line reads "Version 1" (up to 5 minutes). Use a new conversation for this validation; never reuse one from another ticket.
- Options waiting: in that conversation send "Show me other ways to compare the genders, as options to choose from" and wait up to 3 minutes until the last thing in the conversation is a box titled "Options for the analysis" with the tag "Needs your answer". Call N the number of options the head counts ("1 of N").

## Steps

In the table `\|` stands for the character `|`.

| # | Do | Expect |
|---|---|---|
| 1 | Read the composer | its placeholder is "Say which one you want, or ask for other options" and the line under it reads "The Assistant is waiting for your answer above" |
| 2 | Read the box | the head reads "1 of N"; no tick box of the box is ticked; "Add the chosen" is disabled |
| 3 | Tick the large option in view, press "Next option", tick that one, then reload the page and wait up to 1 minute for the box | the box shows again with the primary button reading "Add the 2 chosen" |
| 4 | Read the version line of the analysis in the panel | "Version 1" |
| 5 | Press "Add the 2 chosen" and wait up to 6 minutes until the work line of the last turn reads "Worked for …" | the box is gone; a line on the person's side starts with "You chose"; the version line reads "Version 2" |
| 6 | Send "Show me two more ways, as options to choose from", wait up to 3 minutes for the box, press "Cancel" and wait up to 1 minute | the box is gone, the conversation shows "You cancelled the options" and the version line still reads "Version 2" |
| 7 | `pnpm --filter @titration/web exec vitest run src/stores src/shell --reporter=verbose` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel | exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST http://localhost:5374/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
