# Validation 01 · Conformance resource types are not the Organization's data

Feature: `loads-through-hie` · Epic: `01-fresh-shape` · Ticket: `01-conformance-types-hidden`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, mcp http://localhost:5360, HFS http://localhost:5370, HIE http://localhost:5371.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5362/health` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5371/health` prints `200`.

## Preconditions

- `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/SearchParameter?_summary=count'` shows a `total` above 0 (HFS ships them; nothing to load).
- Other validators deliver data and create views named `val_*` on this stack at the same time; use only the ids that carry your own `N`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape` | Last line `200`; no item's `resourceType` is CapabilityStatement, StructureDefinition, ImplementationGuide, SearchParameter, MessageDefinition, OperationDefinition, CompartmentDefinition, StructureMap, GraphDefinition, ExampleScenario, ViewDefinition or Library |
| 2 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape/SearchParameter` | Last line `404`; the body holds `resource-type-not-found` |
| 3 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape/CompartmentDefinition` | Last line `404`; the body holds `resource-type-not-found` |
| 4 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"definition":{"resourceType":"ViewDefinition","name":"val_search_parameters","resource":"SearchParameter","status":"active","select":[{"column":[{"name":"id","path":"id","description":"The id"}]}]}}' http://localhost:5362/analyses/views` | Last line `422`; the body holds `no-data` |
| 5 | `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5370/ViewDefinition?name=val_search_parameters&_summary=count'` | `"total":0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
