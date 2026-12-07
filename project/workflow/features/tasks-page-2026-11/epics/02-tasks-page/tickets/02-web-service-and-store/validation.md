# Validation 02 · The web's tasks service and store

Feature: `tasks-page` · Epic: `02-tasks-page` · Ticket: `02-web-service-and-store`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/tasks-page`, each command prefixed with `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.0/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin` (written `ENV` below).

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ENV pnpm --filter @titration/web check 2>&1 \| tail -3; echo exit=${PIPESTATUS[0]}` | `exit=0` |
| 2 | `ENV pnpm --filter @titration/web exec vitest run src/services/tasks src/stores/tasks src/shell/boundary.test.ts 2>&1 \| grep -E 'Test Files\|Tests ' \| tail -2` | Both lines say `passed` and neither says `failed`; `Test Files` counts at least 3 |
| 3 | In the browser open `http://localhost:5374/tasks`, wait for the page head "Tasks", then list the network requests | A request to a URL containing `/api/titration/tasks` exists with status 200 |
| 4 | In the browser evaluate `fetch('/api/titration/tasks').then(r => r.status)` | `200` |
| 5 | For the request of step 3, read its request headers | `x-organization-id` is `northgate-health` and `x-user-id` is `maya` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
