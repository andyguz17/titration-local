# Validation 01 · Organization clock read

Feature: `assistant-context-and-tools` · Epic: `01-assistant-clock` · Ticket: `01-organization-clock-read`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w "%{http_code}" -H "X-Organization-Id: northgate-health" http://localhost:5362/home/upcoming` prints 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w "\n%{http_code}" -H "X-Organization-Id: northgate-health" http://localhost:5362/organization/clock` | Status 200; the body is a JSON object whose keys are exactly `timeZone`, `observedAt`, `dayEndsAt` |
| 2 | Read `timeZone` of step 1 | "America/Chicago" |
| 3 | Compare `observedAt` of step 1 with `date -u +%FT%TZ` run right after | The two instants differ by less than 60 seconds |
| 4 | `curl -s -H "X-Organization-Id: northgate-health" http://localhost:5362/home/upcoming` and compare the text format of its `observedAt` and `dayEndsAt` with step 1 | Same format (same offset or Z notation, same precision pattern); same `timeZone` value |
| 5 | `curl -s -w "\n%{http_code}" http://localhost:5362/home/upcoming` and `curl -s -w "\n%{http_code}" http://localhost:5362/organization/clock` (no header) | Both answer the same status and the same `code` value in the body |
| 6 | `curl -s -w "\n%{http_code}" -H "X-Organization-Id: no-such-organization" http://localhost:5362/organization/clock` and the same header on `/home/upcoming` | Both answer the same status and the same `code` value |
| 7 | `curl -s http://localhost:5362/openapi/v1.json` and look for the path | The `paths` object has the key `/organization/clock` with a `get` |
| 8 | `grep -n "organization/clock" /home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools/services/titration/README.md` | At least one line |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
