# Validation 02 · Version and uptime in the Assistant's `/health`

Feature: `health-version-and-fixes` · Epic: `03-service-health` · Ticket: `02-assistant-health-version`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Assistant http://localhost:3100.
```

Ready when: `curl -s http://localhost:3100/health` answers 200.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/health-version-and-fixes`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:3100/health \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['status'], d['service'], d['version'], type(d['uptime_seconds']).__name__, d['started_at'][-1], d['timestamp'][-1], 'model' in d)"` | `ok assistant dev float Z Z True` (`int` instead of `float` also passes) |
| 2 | `grep -n 'TITRATION_VERSION=' services/assistant/Dockerfile` | One line containing `TITRATION_VERSION=${VERSION}` |
| 3 | `pnpm --filter @titration/assistant test 2>&1 \| tail -5` | Green, no failed test |
| 4 | `pnpm --filter @titration/assistant test:e2e 2>&1 \| tail -5` | Green, no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
