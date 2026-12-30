# Validation 02 · The Assistant can read the page of a playbook or of an analysis in the Library

Feature: `analysis-page-craft` · Epic: `05-free-pages` · Ticket: `02-read-reference-pages`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600, mcp http://localhost:5760.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5762/health` prints `200`.

## Preconditions

- No playbook is installed for the Organization (a fresh slot has none).
- Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-page-craft` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline: `pnpm --filter @titration/mcp test 2>&1 \| tail -5` | Every test passed, none failed |
| 2 | Offline: `pnpm --filter @titration/titration test 2>&1 \| tail -5` | Every test passed, none failed |
| 3 | Offline: `grep -c 'titration_read_playbook_page\|titration_list_reference_pages' services/mcp/README.md` | 2 or more |
| 4 | Open http://localhost:5774, start a new Conversation and send `Which pages can you read as references for how an analysis is drawn? List their titles.` | The answer lists titles that include "Tests Pending at Discharge" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
