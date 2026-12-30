# Validation 02 · The rule of "New in version N"

Feature: `preview-eye-travel` · Epic: `01-colours-of-what-is-new` · Ticket: `02-mark-rule`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: GET http://localhost:5274 answers 200 and GET http://localhost:3100/health answers 200.

## Preconditions

- MANDATORY: never call any `mcp__playwright__*` tool; other validators work at the same time. Drive your own browser with a Playwright script of your own (the `playwright` package of `packages/ui/node_modules`, Chromium of `~/.cache/ms-playwright`), window 1440 by 1000, one short script per step, each under 100 seconds (longer only while the Assistant works).
- The page of the analysis is inside a frame `artifact-frame.html`: read and press what is in it through the frames. The box of a preview is in the main document.
- The Assistant's words and names are its own: never judge them.
- **Make an analysis**: on http://localhost:5274 start a new conversation, send "How are we doing on tests pending at discharge?" and wait until the turn ends and the page is drawn on the right (up to 10 minutes). If the Assistant asks something, take its first suggestion. Use your own conversation.
- **Get a preview**: in that conversation send "Is the share of pending tests going up? Just tell me here." and wait for the end of the turn. If no box says "not in the analysis yet", send once "Show me that as a chart I could add later." For another preview ask "Which tests are pending most often? Just tell me here." A box is needed after the second message.
- **Film a press**: press, and take a picture of the window every 150 ms for 5 seconds. Then look at the pictures in order. Exact times are not judged.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Make an analysis and get a preview. Press "Add to analysis" and wait until the version line reads "Version 2" | the new part has a thin rule on its left, of more than one colour (violet, pink, orange), and a tag "New in version 2" with a soft tint of the same colours |
| 2 | Take two pictures of the rule 4 seconds apart | the colours are in different places |
| 3 | Scroll the page of the analysis to the top and press "1 new in this version" | the page goes to the new part |
| 4 | Send "Change the title of the first chart or table to one that is shorter" and wait for the next version | what is marked as new has the same rule of colours, with a tag of the newest version; the part added before has none |
| 5 | Set the browser to reduced motion, reload, and take two pictures of the rule 4 seconds apart | the rule has its colours, and the two pictures are the same |
| 6 | `pnpm --filter @helios/ui check` and then `pnpm --filter @helios/ui test` in /home/andres/Helios/titration/.claude/worktrees/preview-eye-travel | both exit with code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
