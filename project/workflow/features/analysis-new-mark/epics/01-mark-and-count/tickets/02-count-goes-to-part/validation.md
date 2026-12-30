# Validation 02 · The count on the line and its click to the next part

Feature: `analysis-new-mark` · Epic: `01-mark-and-count` · Ticket: `02-count-goes-to-part`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

## Preconditions

- Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-new-mark` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline: `pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2 && pnpm --filter @titration/web test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2` | Both runs pass with no failure |
| 2 | Open http://localhost:5774, start a new Conversation, type `How many laboratory reports are there by status, and how did that change by month?` and send; wait until the Assistant's answer ends (10 minutes at most) | An analysis shows; no element with `data-slot="new-count"` exists on the page |
| 3 | Send `Add a table of the ten most common tests at the end, and change the sentence under the title to say who should read this`; wait until the answer ends | An element with `data-slot="new-count"` shows on the line under the header, after the sentence and the time; its text is `K new in this version` where K equals the count of `data-slot="new-mark"` elements in the panel's frame, and K is 1 or more |
| 4 | Scroll the frame to its top if K is 1, then click the count; with one browser_evaluate read whether the last `data-slot="new-mark"` element's top is inside the frame's viewport | For K = 1 it is inside the viewport. For K of 2 or more: after the first click the first marked part is inside the viewport |
| 5 | Click the count K more times, reading after each click which marked part's top is nearest the top of the frame's viewport | The parts are visited in page order and the click after the last one shows the first again |
| 6 | Press Tab until the count has focus, then press Enter | The count shows a focus ring; Enter goes to a marked part as a click does |
| 7 | Reload the page | The count shows the same text as in step 3 |
| 8 | Check the browser console messages | No error-level message since step 2 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
