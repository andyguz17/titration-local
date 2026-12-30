# Validation 03 · Only the latest version marks; the web stops keeping Seen

Feature: `analysis-new-mark` · Epic: `01-mark-and-count` · Ticket: `03-latest-version-only`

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
| 1 | Offline: `pnpm --filter @titration/web test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2` | The run passes with no failure |
| 2 | Offline: `grep -rn -E 'markBlockSeen\|block-seen\|SeenFailure\|SeenMessage\|could not be kept' apps/web/src \| wc -l` | `0` |
| 3 | Open http://localhost:5774, start a new Conversation, type `How many laboratory reports are there by status, and how did that change by month?` and send; wait until the answer ends (10 minutes at most). Then send `Add a table of the ten most common tests at the end` and wait until the answer ends | The line under the header shows Version 2 and an element with `data-slot="new-count"`; the frame has at least one `data-slot="new-mark"` |
| 4 | Open the list of versions and open version 1 | The frame has 0 elements with `data-slot="new-mark"`; the page has no element with `data-slot="new-count"` |
| 5 | Go back to version 2 and reload the page | The mark and the count show as in step 3 |
| 6 | Send `Add a sentence at the top saying who should read this`; wait until the answer ends | The line shows Version 3; every `data-slot="new-tag"` in the frame reads `New in version 3`; the table added in step 3 is not inside any `data-slot="new-mark"` element |
| 7 | Open the list of versions and open version 2 | 0 elements with `data-slot="new-mark"`; no `data-slot="new-count"` |
| 8 | Check the network requests since step 3 | No request whose address ends in `/seen` |
| 9 | Check the browser console messages | No error-level message since step 3 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
