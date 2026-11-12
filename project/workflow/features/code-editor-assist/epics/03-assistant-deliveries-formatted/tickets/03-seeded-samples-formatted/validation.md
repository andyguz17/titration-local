# Validation 03 · The seeded samples are stored formatted

Feature: `code-editor-assist` · Epic: `03-assistant-deliveries-formatted` · Ticket: `03-seeded-samples-formatted`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200.

## Preconditions

- The stack was started on fresh volumes after this ticket's change (the orchestrator runs `stack.py code-editor-assist down --purge` then `up`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` then, for every id, `curl -s http://localhost:5562/analyses/<id> -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"`; with a script, list every block whose `language` is `json` and whose `code` has no newline | the list is empty |
| 2 | For every block with language `sql`, `python` or `json` in those analyses, POST its `code` and language to `http://localhost:5562/code/format` | every answer is 200 with `"changed":false` |
| 3 | For each seeded analysis, start a run (`curl -s -X POST http://localhost:5562/analyses/<id>/runs -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -H "Idempotency-Key: cea-<id>" -d '{}'`), then read the run until it ends | every block of every run has status ok |
| 4 | Open `http://localhost:5574`, open analysis A in the Editor, Block actions on the last block, Add block after, Chart; open its code | the editor shows several lines; the first is `{{` and one line contains `"schemaVersion": 1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
Delete the chart block added in step 4.
```
