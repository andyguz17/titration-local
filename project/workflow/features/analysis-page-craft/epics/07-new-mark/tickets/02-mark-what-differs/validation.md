# Validation 02 · The page marks every block that differs from the previous version

Feature: `analysis-page-craft` · Epic: `07-new-mark` · Ticket: `02-mark-what-differs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600, mcp http://localhost:5760.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

## Preconditions

- No playbook is installed for the Organization (a fresh slot has none).
- Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-page-craft` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline: `pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2 && pnpm --filter @titration/web test:frame 2>&1 \| tail -3` | Both runs pass with no failure |
| 2 | Open http://localhost:5774, start a new Conversation, type `How many laboratory reports are there by status, and how did that change by month?` and send; wait until the Assistant's answer ends (10 minutes at most) | The answer ends with an analysis shown; no block carries a mark (count elements with `data-slot="new-mark"` in the panel's frame: 0) |
| 3 | Send `Add a small drawing of your own at the end that shows the share of each status, and change the sentence under the title to say who should read this`; wait until the answer ends, then scroll the panel to its end and back to the top | At least 2 marks were shown: one on the drawing at the end and one on the sentence under the title |
| 4 | Press Seen on one mark, then reload the page and scroll the panel through | That block has no mark; the other still has it |
| 5 | Open the list of versions and open version 1 | No block carries a mark |
| 6 | Check the browser console messages | No error-level message since step 2 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
