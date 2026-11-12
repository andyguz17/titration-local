# Validation 01 · The resources a block can reach

Feature: `code-editor-assist` · Epic: `07-suggestions` · Ticket: `01-suggestions-endpoint`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200.

## Preconditions

- An analysis with a Query block, a Compute block and a Chart block exists: `curl -s http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` lists the seeded samples; use the first one whose blocks include the three types and note its id as A (open `http://localhost:5574`, Analyses, that analysis, Editor).
- Analysis A has a completed run.
- Note B1 the id of the first block of A and BN the id of a block at position 3 or later.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w "\n%{http_code}" http://localhost:5562/analyses/A/blocks/BN/code-resources -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` | last line `200`; `viewsAvailable` true; `views` has 1 or more items, each with `name` and a non-empty `columns`; `outputs` has 1 or more items, each with `name`, `kind` and `blockPosition` lower than the position of BN |
| 2 | `curl -s http://localhost:5562/analyses/A/blocks/B1/code-resources -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` | `outputs` is an empty list |
| 3 | `curl -s -o /dev/null -w "%{http_code}" http://localhost:5562/analyses/A/blocks/cea-nope/code-resources -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` | `404` |
| 4 | `curl -s http://localhost:5562/openapi/v1.json | grep -c "GetBlockCodeResources"` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
