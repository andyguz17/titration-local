# Validation 02 · The box leaves and returns with every option

Feature: `assistant-options-carousel` · Epic: `04-more-options` · Ticket: `02-box-leaves-and-returns`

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
| 1 | Note N and the names of the N small buttons. Tick the large option in view. In ONE script: type "Show me more ways, by age group this time", send it, and 5 seconds later count the boxes titled "Options for the analysis" in the conversation and read whether the last turn is still working | while the last turn is working the count is 0 (if the turn already ended within 5 seconds, this step passes) |
| 2 | Wait up to 6 minutes until a box waits or the work line of the last turn reads "Worked for …" | exactly one box "Options for the analysis" is in the conversation and nothing of the conversation is under it |
| 3 | Read the head and the small buttons | one of two: (a) the head reads "K of M" with M larger than N, the first N small buttons have the names noted before in the same order, and the small button with `aria-current="true"` is not one of those N; or (b) M equals N and the Assistant's last sentence says it has nothing new. Both pass |
| 4 | Read the primary button | "Add the 1 chosen" |
| 5 | Search the whole conversation for the text "More options asked" | not found |
| 6 | If a small button has no drawing and a crossed circle: press it and read the large option. Otherwise skip to the next step | the large option shows "Not possible with your data", its tick box is disabled, it has no button "See it full size", and that small button is the last one |
| 7 | `pnpm --filter @titration/web exec vitest run src/shell src/stores --reporter=verbose` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel | exit code 0 |
| 8 | Press "Cancel" and wait up to 1 minute | the box is gone |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST http://localhost:5374/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
