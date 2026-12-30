# Validation 01 · The travel of Add to analysis

Feature: `preview-eye-travel` · Epic: `02-the-movement` · Ticket: `01-add-travel`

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
| 1 | Make an analysis and get a preview. Film a press of "Add to analysis" in the box of the conversation | in order: a dashed space with colours opens at the end of the page; a copy of the preview with a thin coloured border is over the conversation, then between it and the page, then in the space, larger; no trail of light behind it; at the end the part is in the page |
| 2 | Look at the pictures from the moment the copy is in the space | the figure stays in one place: it does not jump nor vanish |
| 3 | Read the version line and the conversation | "Version 2"; the conversation has "added at the end" and "Take it out" |
| 4 | Reload the page and film 5 seconds without pressing anything | nothing travels |
| 5 | Get another preview, press "Source" at the top of the analysis, and film a press of "Add to analysis" | no copy travels; within 1 minute the version line reads "Version 3" |
| 6 | Set the browser to reduced motion, reload, go to "Visual", get another preview and film a press of "Add to analysis" | no copy and no empty space in any picture; within 1 minute the part is in the page |
| 7 | `pnpm --filter @titration/web check` and then `pnpm --filter @titration/web test` in /home/andres/Helios/titration/.claude/worktrees/preview-eye-travel | both exit with code 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
