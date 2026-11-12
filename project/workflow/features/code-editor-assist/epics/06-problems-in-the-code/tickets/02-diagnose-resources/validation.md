# Validation 02 · Diagnose code: resources that do not exist, and the closest name

Feature: `code-editor-assist` · Epic: `06-problems-in-the-code` · Ticket: `02-diagnose-resources`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200.

## Preconditions

- An analysis with a Query block, a Compute block and a Chart block exists: `curl -s http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` lists the seeded samples; use the first one whose blocks include the three types and note its id as A (open `http://localhost:5574`, Analyses, that analysis, Editor).
- Analysis A has a completed run (start one as in the Run button, or `POST /analyses/A/runs`, and wait until it ends).
- From `curl -s http://localhost:5562/analyses/A -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` note: Q the id of a Query block and one view V it reads with a column C; P the id of a Compute block that is not the first block; O the name of a table output of a block before P; K the id of a Chart block, its `data.datasetId` D and one `series[].field` S.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d` with `{"language":"sql","analysisId":"A","blockId":"Q","code":"select <C with its last letter doubled> from V"}` | last line `200`; 1 problem `no such column: …` with `"replacement":"C"` |
| 2 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d` with `{"language":"sql","analysisId":"A","blockId":"Q","code":"select 1 from cea_zzzzzz"}` | 1 problem `no such table: cea_zzzzzz`; no `replacement` |
| 3 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d` with `{"language":"python","analysisId":"A","blockId":"P","code":"x = ctx.read(\"<O with its last letter removed>\")\noutput(\"s\", len(x))"}` | 1 problem; message ends with `is not an output or a view`; `"replacement":"O"`; `"line":1` |
| 4 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d` with `{"language":"python","analysisId":"A","blockId":"P","code":"y = ctx.output(\"nope\")\noutput(\"s\", cea_undefined)"}` | 2 problems: `nope is not an earlier output` and one whose message contains `Undefined name`; none mentions `ctx` or `output` as undefined |
| 5 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d` with `{"language":"python","code":"y = ctx.output(\"nope\")\noutput(\"s\", cea_undefined)"}` (no analysis) | `problems` is empty |
| 6 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d` with the code of block K where D is replaced by `cea_nodata` | 1 or more problems; one reads `No dataset named \"cea_nodata\"` |
| 7 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d` with the code of block K where S is replaced by `cea_nofield` | one problem reads `No column named \"cea_nofield\" in D` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
