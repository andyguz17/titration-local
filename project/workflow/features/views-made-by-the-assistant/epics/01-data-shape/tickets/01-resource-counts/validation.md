# Validation 01 · Resource types and their counts

Feature: `views-made-by-the-assistant` · Epic: `01-data-shape` · Ticket: `01-resource-counts`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, mcp http://localhost:5360, HFS http://localhost:5370.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200`.

## Preconditions

- The slot's HFS holds the Northgate sample **without its views**. Load it when `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/Patient?_summary=count'` shows `"total":0` (it is safe to repeat; ids are fixed): `cd /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant && source /home/andres/Helios/titration/.claude/toolchain/env.sh && rm -rf /tmp/vmba-data && pnpm --filter @titration/fhir-load generate --out /tmp/vmba-data && rm /tmp/vmba-data/01-views.json && pnpm --filter @titration/fhir-load load /tmp/vmba-data --url http://localhost:5370 --organization northgate-health`. Ready when the same count is above 0.
- Other validators create views named `val_*` on this stack at the same time; ignore views you did not create.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape` | Last line `200`; the body is JSON with an `items` array whose entries each have `resourceType` and `count` |
| 2 | For `Patient`, `Encounter`, `ServiceRequest` and `Observation`: `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/<Type>?_summary=count'` and read `total` | Each `total` equals the `count` of the item with that `resourceType` in step 1 |
| 3 | In the body of step 1, look for an item with `count` 0, and for items named `ViewDefinition` or `Library` | None of them exists |
| 4 | Compare the order of `resourceType` in step 1 with alphabetical order | Same order |
| 5 | `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/analyses/data/shape` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/analyses/views` (both without the Organization header) | The two codes are equal and are not `200` |
| 6 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: val-empty-org' http://localhost:5362/analyses/data/shape` | Last line `200` and the body is `{{"items":[]}}` (spacing aside), or the same answer `curl -s -w '\n%{{http_code}}' -H 'X-Organization-Id: val-empty-org' {T}/analyses/views` gives when that Organization is not accepted |
| 7 | `curl -s http://localhost:5362/openapi/v1.json \| grep -c GetDataShape` (if that address answers 404, `grep -c GetDataShape /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/services/titration/openapi/titration.json`) | A number above 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
