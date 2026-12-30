# Validation 01 · The eye: the option at full size

Feature: `assistant-options-carousel` · Epic: `03-full-size` · Ticket: `01-eye-full-size`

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
| 1 | Press the button "See it full size" of the large option in view and wait up to 30 seconds | in the frame of the analysis a block shows the text "Option · not in the analysis yet", a tick box labelled "Choose this option" and a button "Close full size"; in the box the eye has `aria-pressed="true"`; the version line reads "Version 1" |
| 2 | Read the block's content, press "Next option" in the box, wait up to 30 seconds and read it again | the head of the box reads "2 of N" and the block's content changed |
| 3 | Tick "Choose this option" in the block | the primary button of the box reads "Add the 1 chosen" |
| 4 | Untick the large option in the box | the tick box "Choose this option" of the block is not ticked and the primary button reads "Add the chosen" |
| 5 | Press "Close full size" | the block is gone from the page of the analysis; the eye has `aria-pressed="false"`; the version line reads "Version 1" |
| 6 | Press the eye again, then press "Cancel" in the box and wait up to 1 minute | the box and the block are gone |
| 7 | `pnpm --filter @titration/web exec vitest run src/shell src/artifact-frame --reporter=verbose` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel | exit code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST http://localhost:5374/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
