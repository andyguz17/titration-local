# Validation 03 · The five task tools

Feature: `tasks-assistant` · Epic: `01-read-and-note` · Ticket: `03-mcp-task-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200` and `curl -s http://localhost:3200/health` contains `"mcp":"available"`.

## Preconditions

- The literal prefix `PRE` for the offline step: `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. Run it in `/home/andres/Helios/titration/.claude/worktrees/tasks-assistant`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:3200/capabilities -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' | python3 -c "import json,sys,re; print(sorted(set(re.findall(r'titration_[a-z_]*task[a-z_]*', sys.stdin.read()))))"` | `['titration_add_task_note', 'titration_create_task', 'titration_get_task', 'titration_list_tasks', 'titration_update_task']` |
| 2 | `PRE pnpm --filter @titration/mcp test` | Exit 0; no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
