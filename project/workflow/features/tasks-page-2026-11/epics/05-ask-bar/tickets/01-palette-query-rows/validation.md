# Validation 01 · The palette accepts rows that depend on what is typed

Feature: `tasks-page` · Epic: `05-ask-bar` · Ticket: `01-palette-query-rows`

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
| 1 | `ENV pnpm --filter @titration/web exec vitest run src/shell/Palette src/stores/palette src/shell/boundary.test.ts 2>&1 \| grep -E 'Test Files\|Tests ' \| tail -2` | Both lines say `passed` and neither says `failed` |
| 2 | Open `http://localhost:5374/reports`, press Ctrl K, type `ana` | The Ask bar is open; it lists at least one row containing "Analyses"; there is no heading "Create a task" |
| 3 | Clear the text and type `home` | A row containing "Home" is listed |
| 4 | Press Escape | The Ask bar is closed and the address is still `/reports` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
