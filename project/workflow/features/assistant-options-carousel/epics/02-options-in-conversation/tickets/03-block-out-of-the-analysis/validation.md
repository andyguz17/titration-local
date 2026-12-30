# Validation 03 · The block out of the analysis

Feature: `assistant-options-carousel` · Epic: `02-options-in-conversation` · Ticket: `03-block-out-of-the-analysis`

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
| 1 | In the frame of the analysis in the panel, count the elements `[data-slot=options-offer]` and search its text for "The Assistant is waiting for your choice" | 0 elements and the text is not there |
| 2 | `grep -rn "OptionsOffer\|OptionsDots\|ChosenLine" /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel/packages/ui/src /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel/apps/web/src \| wc -l` | 0 |
| 3 | `grep -rn "grid-cols-2" /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel/packages/ui/src/components/options \| wc -l` | 0 |
| 4 | `pnpm --filter @helios/ui check` and `pnpm --filter @titration/web check` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel | both exit code 0 |
| 5 | `pnpm --filter @helios/ui test` and `pnpm --filter @titration/web test` in /home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel | both exit code 0 |
| 6 | Press "Cancel" and wait up to 1 minute | the box is gone |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the conversation of this validation: POST http://localhost:5374/api/assistant/conversations/delete with body {"ids":["<the id in the page address>"]} and headers X-Organization-Id: northgate-health, X-User-Id: maya.
```
