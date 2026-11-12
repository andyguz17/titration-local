# Validation 01 · Remove Conversations without an origin

Feature: `health-version-and-fixes` · Epic: `01-conversation-origin` · Ticket: `01-assistant-origin-cleanup`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100.
```

Ready when: `curl -s http://localhost:3100/health` answers 200 with `"service":"assistant"`.

Run the offline commands in `/home/andres/Helios/titration/.claude/worktrees/health-version-and-fixes` with the toolchain environment of the feature's session (the orchestrator gives the literal prefix).

## Preconditions

- The PostgreSQL container of the stack is the one that mounts the volume `titration-postgres-data-health-version-and-fixes`. Find it with: `C=$(docker ps --filter volume=titration-postgres-data-health-version-and-fixes --format '{{.Names}}' | head -1)`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I /tmp/claude-1000/-home-andres-Helios-titration/8ad80e8a-e66b-4957-b846-72ca456bafd1/scratchpad/psql.py postgres-xszfxfdt assistant -c '\d conversations'` | The `origin` row reads `jsonb` and `not null` |
| 2 | `python3 -I /tmp/claude-1000/-home-andres-Helios-titration/8ad80e8a-e66b-4957-b846-72ca456bafd1/scratchpad/psql.py postgres-xszfxfdt assistant -tAc "select count(*) from conversations where origin is null"` | `0` |
| 3 | `python3 -I /tmp/claude-1000/-home-andres-Helios-titration/8ad80e8a-e66b-4957-b846-72ca456bafd1/scratchpad/psql.py postgres-xszfxfdt assistant -tAc "select count(*) from schema_migrations where name like '0014_%'"` | `1` |
| 4 | `python3 -I /tmp/claude-1000/-home-andres-Helios-titration/8ad80e8a-e66b-4957-b846-72ca456bafd1/scratchpad/psql.py postgres-xszfxfdt assistant -c "insert into conversations (id, origin) values ('validation-null-origin', null)"` | An error that contains `null value in column "origin"` and `not-null`. (If other columns are also mandatory, the error may name one of them instead: any `not-null` violation passes, because the insert must fail.) |
| 5 | `curl -s -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: validator' http://localhost:3100/conversations` | 200; every item of `conversations` has `origin.path` and `origin.label` (an empty array also passes) |
| 6 | `pnpm --filter @titration/assistant test 2>&1 \| tail -5` | The run ends green with no failed test |
| 7 | `pnpm --filter @titration/assistant test:e2e 2>&1 \| tail -5` | The run ends green with no failed test |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing (step 4 inserts no row)
```
