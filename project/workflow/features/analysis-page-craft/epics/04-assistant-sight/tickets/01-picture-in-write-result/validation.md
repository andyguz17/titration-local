# Validation 01 · The write's result carries a picture of the page

Feature: `analysis-page-craft` · Epic: `04-assistant-sight` · Ticket: `01-picture-in-write-result`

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
| 1 | Open http://localhost:5774, start a new Conversation, type `How many laboratory reports are there by status, and how did that change by month?` and send; wait until the Assistant's answer ends (10 minutes at most) | The answer ends with an analysis shown |
| 2 | `grep '"assistant.page_check"' /home/andres/Helios/titration/.claude/workflow/features/analysis-page-craft/stack.log \| tail -1` | `pictureTiles` is 1 or more and `pictureBytes` is above 0 |
| 3 | `docker exec $(docker ps --format '{{.Names}}' \| grep -i postgres \| head -1) sh -c "pg_dump -U postgres --data-only \$(psql -U postgres -Atc \"select datname from pg_database where datname like '%assistant%' limit 1\") \| grep -c -E 'iVBORw0KGgo\|/9j/4AAQ'"` | `0` |
| 4 | In the browser's network list of the Conversation page, search the turn's stream for `iVBORw0KGgo` | Not found |
| 5 | Offline: `pnpm --filter @titration/assistant test 2>&1 \| tail -5` | Every test passed, none failed; a passing test name contains `no image input` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
