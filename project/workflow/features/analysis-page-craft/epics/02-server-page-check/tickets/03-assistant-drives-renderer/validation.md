# Validation 03 · The assistant service checks each revision in the renderer

Feature: `analysis-page-craft` · Epic: `02-server-page-check` · Ticket: `03-assistant-drives-renderer`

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
| 1 | Offline: `pnpm --filter @titration/assistant test 2>&1 \| tail -6` | Every test passed, none failed |
| 2 | Offline: `grep -rn 'check_analysis_page\|KeptWrite\|AbsentWrite\|closedWriteResult' services/assistant/src apps/web/src --include=*.ts --include=*.tsx \| grep -v -c '\.spec\.\|\.test\.'` | `0` |
| 3 | Open http://localhost:5774, start a new Conversation, type `How many laboratory reports are there by status, and how did that change by month?` and send; wait until the Assistant's answer ends (10 minutes at most) | The answer ends; an analysis is shown beside the Conversation with at least one number or drawing |
| 4 | Start a second new Conversation, send `Which tests are repeated most often during a stay?`, and close the browser tab 5 seconds after sending. Wait 6 minutes, open http://localhost:5774 and open that Conversation | The Assistant's answer is complete and its analysis opens and shows; the Conversation is not waiting |
| 5 | `grep -c 'client-tool' /home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/stack.log` restricted to lines after the stack start that mention a page check | No line pairs a page check with a client-tool pause |
| 6 | `docker stop $(docker ps --format '{{.Names}}' \| grep page-renderer \| head -1)` is NOT run by the validator; instead read the unit result of step 1 | The suite includes a passing test whose name contains `not checked` and one whose name contains `aborted` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (the Conversations stay)
```
