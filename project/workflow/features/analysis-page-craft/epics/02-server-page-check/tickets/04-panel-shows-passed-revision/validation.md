# Validation 04 · The panel shows the revision that passed, told by the server

Feature: `analysis-page-craft` · Epic: `02-server-page-check` · Ticket: `04-panel-shows-passed-revision`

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
| 1 | Offline: `pnpm --filter @titration/web test 2>&1 \| grep -E 'Tests +\|failed' \| tail -3` | A `Tests` line with `passed` and no `failed` |
| 2 | Offline: `grep -rln 'PageChecks\|page-checks' apps/web/src \| wc -l` | `0` |
| 3 | Open http://localhost:5774, start a new Conversation, type `How many laboratory reports are there by status, and how did that change by month?` and send; wait until the Assistant's answer ends (10 minutes at most), watching the trace | The trace shows "Checking the page…" at least once; when the answer ends the analysis is shown |
| 4 | Reload the browser page | The same analysis is shown, with the same title |
| 5 | Send `Add a sentence under the title that says who should read this`; while the Assistant works, look at the panel | The earlier page stays visible until the new version appears; no error text replaces it |
| 6 | Check the browser console messages | No error-level message since step 3 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
