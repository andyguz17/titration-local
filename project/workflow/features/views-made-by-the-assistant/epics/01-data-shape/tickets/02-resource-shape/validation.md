# Validation 02 · Filled elements and frequent coded values of a resource type

Feature: `views-made-by-the-assistant` · Epic: `01-data-shape` · Ticket: `02-resource-shape`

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
| 1 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape/Observation > /tmp/val-shape-obs.txt; tail -1 /tmp/val-shape-obs.txt` | `200` |
| 2 | Read `count`, `sampled`, and the first three entries of `elements` and of `codedValues` in that file | `count` equals the `total` of `Observation?_summary=count` in HFS; `sampled` is between 1 and 200; each `elements` entry has `path` and `filled` with `filled` between 1 and `sampled`; each `codedValues` entry has `path` and `values` whose items have `system`, `code`, `count` |
| 3 | In `elements`, look for the paths `status`, `code.coding.code` and `subject.reference` | All three are present |
| 4 | In `codedValues`, find the entry whose `path` is `code.coding` (the sample's Observations carry no `category`) | It exists and its first value has the highest `count` of that entry |
| 5 | `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/Patient?_count=1'` and note the first patient's `name[0].family`, `birthDate` and `id`; then `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape/Patient > /tmp/val-shape-pat.txt` and `grep -c -F -e '<family>' -e '<birthDate>' -e '<id>' /tmp/val-shape-pat.txt` | `0` |
| 6 | `grep -c -e '"div"' -e '<div' /tmp/val-shape-pat.txt /tmp/val-shape-obs.txt` | `0` for both files |
| 7 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape/Medication` and `.../shape/NotAType` | Both end with `404` and both bodies contain `resource-type-not-found` |
| 8 | `curl -s http://localhost:5362/openapi/v1.json \| grep -c GetResourceShape` (if that address answers 404, `grep -c GetResourceShape /home/andres/Helios/titration/.claude/worktrees/views-made-by-the-assistant/services/titration/openapi/titration.json`) | A number above 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/val-shape-obs.txt /tmp/val-shape-pat.txt
```
