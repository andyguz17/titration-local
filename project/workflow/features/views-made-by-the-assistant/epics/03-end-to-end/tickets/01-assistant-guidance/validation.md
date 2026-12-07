# Validation 01 · The Assistant knows the tools that look at the data and save a view

Feature: `views-made-by-the-assistant` · Epic: `03-end-to-end` · Ticket: `01-assistant-guidance`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, mcp http://localhost:5360, HFS http://localhost:5370.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3200/health` prints `200`.

## Preconditions

- The slot's HFS holds the Northgate sample **without its views**. Load it when `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/Patient?_summary=count'` shows `"total":0` (it is safe to repeat; ids are fixed): `cd /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant && source /home/andres/Helios/titration/.claude/toolchain/env.sh && rm -rf /tmp/vmba-data && pnpm --filter @titration/fhir-load generate --out /tmp/vmba-data && rm /tmp/vmba-data/01-views.json && pnpm --filter @titration/fhir-load load /tmp/vmba-data --url http://localhost:5370 --organization northgate-health`. Ready when the same count is above 0.
- Other validators create views named `val_*` on this stack at the same time; ignore views you did not create.
- Note the views that exist before you start: `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views > /tmp/val-g-before.json`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5374, start a new conversation and send: `How many laboratory orders were placed per month?` Wait until the answer is complete (the composer accepts a new message), up to 10 minutes | An answer is shown |
| 2 | Read the answer | It carries at least one number per month or a table or chart of months; it does not contain `no data loaded`, `has no data` or `Data sources` |
| 3 | `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/views > /tmp/val-g-after.json` and compare with `/tmp/val-g-before.json`, leaving out names that start with `val_` | At least one view not named `val_*` exists after; if none existed before, at least one is new |
| 4 | In `/tmp/val-g-after.json`, look at the columns of each view not named `val_*` | Every column has a non-empty `meaning` (the field under which `GET /analyses/views` lists a column's description) |
| 5 | `pnpm --filter @titration/assistant test 2>&1 \| tail -5` | The run ends with 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/val-g-before.json /tmp/val-g-after.json  # the views the Assistant made stay: nothing removes a view (ADR 0037 point 7)
```
