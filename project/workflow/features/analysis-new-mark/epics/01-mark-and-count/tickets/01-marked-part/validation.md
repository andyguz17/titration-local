# Validation 01 · The marked part: a rule and a tag

Feature: `analysis-new-mark` · Epic: `01-mark-and-count` · Ticket: `01-marked-part`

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
| 1 | Offline: `pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2 && pnpm --filter @titration/web test:frame 2>&1 \| tail -3` | Both runs pass with no failure |
| 2 | Offline: `grep -rn -i -E 'new-orb\|new-dots\|new-mark-orb\|NewComponentsBelow\|NewBar\|more new component' packages/ui/src apps/web/src apps/web/frame-test \| wc -l` | `0` |
| 3 | Open http://localhost:5774, start a new Conversation, type `How many laboratory reports are there by status, and how did that change by month?` and send; wait until the Assistant's answer ends (10 minutes at most) | An analysis shows; in the panel's frame the count of elements with `data-slot="new-mark"` is 0 |
| 4 | Send `Add a table of the ten most common tests at the end`; wait until the answer ends; scroll the panel's frame to its end | At least one element with `data-slot="new-mark"` exists; the last one contains the table and has above it an element with `data-slot="new-tag"` whose text is exactly `New in version 2` |
| 5 | In the frame, with one browser_evaluate, read from the last `data-slot="new-mark"` element the computed `border-left-width`, `padding-left`, `background-color`, and from its `data-slot="new-tag"` the computed `font-size`, `font-weight`, `border-top-left-radius` | `2px`, `16px`, a transparent background (`rgba(0, 0, 0, 0)`); `11px`, `600`, `4px` |
| 6 | Hover the table, then press Tab until focus is inside the frame; search the whole page and the frame for the text `Seen` and for a button whose name contains `below` | Neither exists; nothing appeared on hover or focus |
| 7 | Check the browser console messages | No error-level message since step 3 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
