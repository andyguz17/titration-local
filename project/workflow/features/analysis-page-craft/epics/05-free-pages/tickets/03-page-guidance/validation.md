# Validation 03 · The Assistant's guidance for a page: free drawing, its best creative work, references first

Feature: `analysis-page-craft` · Epic: `05-free-pages` · Ticket: `03-page-guidance`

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
| 1 | Offline: `pnpm --filter @titration/assistant test 2>&1 \| tail -5` | Every test passed, none failed |
| 2 | Offline: `grep -rc 'Prefer these parts' services/assistant/.agent \| grep -v ':0' \| wc -l` | `0` |
| 3 | Offline: `ls services/assistant/.agent/skills/product/page-craft/SKILL.md && grep -c 'titration_list_reference_pages' services/assistant/.agent/skills/product/page-craft/SKILL.md` | The file is listed and the count is 1 or more |
| 4 | Open http://localhost:5774, start a new Conversation, type `How many laboratory reports are there by status, and how did that change by month?` and send; wait until the Assistant's answer ends (10 minutes at most) | The answer ends with an analysis shown |
| 5 | In the panel's frame, evaluate `document.querySelectorAll('svg').length + document.querySelectorAll('style').length` (the frame is the `iframe` of the analysis panel; run it once) | 1 or more |
| 6 | Check the browser console messages | No error-level message since step 4 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
