# Validation 05 · The duration of each page check is measured and no slower than before

Feature: `analysis-page-craft` · Epic: `02-server-page-check` · Ticket: `05-check-timing`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600, mcp http://localhost:5760.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

## Preconditions

- No playbook is installed for the Organization (a fresh slot has none).
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/baseline.md` exists and states a median in milliseconds.
- Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-page-craft` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5774, start a new Conversation, type `How many laboratory reports are there by status, and how did that change by month?` and send; wait until the Assistant's answer ends (10 minutes at most) | The answer ends with an analysis shown |
| 2 | Open http://localhost:5774, start a new Conversation, type `Which tests are repeated most often during a stay?` and send; wait until the Assistant's answer ends (10 minutes at most) | The answer ends with an analysis shown |
| 3 | `grep -o '"assistant.page_check"[^}]*durationMs"*:[0-9]*' /home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/stack.log \| grep -o '[0-9]*$' \| sort -n` | At least 2 numbers; their median is not above the median written in `baseline.md` |
| 4 | `grep '"assistant.page_check"' /home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/stack.log \| head -1` | The line has `analysisId`, `revision`, `durationMs`, `renderMs`, `passed`, `pictureTiles`, `pictureBytes` and no sentence of the page |
| 5 | Offline: `grep -c 'assistant.page_check' services/assistant/README.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
