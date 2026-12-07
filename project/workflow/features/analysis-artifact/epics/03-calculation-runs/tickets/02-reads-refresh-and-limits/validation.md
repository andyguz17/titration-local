# Validation 02 · Python, reads, refresh and limits

Feature: `analysis-artifact` · Epic: `03-calculation-runs` · Ticket: `02-reads-refresh-and-limits`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- C1, a page analysis: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VAL e03t02","conversationId":"val-e03t02","origin":{"kind":"assistant"}}'` Note `id` as `A1`.
- V1, a view to read: `curl -s $T/analyses/views "${H[@]}"`; note the name of the first view listed as `V1`.
- W, write a calculation named `<n>` with body `<b>`: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A1/calculations/<n> "${H[@]}" -d '<b>'`
- R, ask for `<n>` with parameters `<p>`: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/A1/calculations/<n>/results "${H[@]}" -d '{"parameters":<p>}'`
- G, read results `<ids>`: `curl -s "$T/analyses/A1/calculation-results?ids=<ids>" "${H[@]}"`; repeat every second, at most 60 times, until no status is `queued` or `running`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | W with `totals` and `{"language":"sql","code":"select count(*) as n from V1","parameters":[],"reads":[]}`; W with `double` and `{"language":"python","code":"import pandas as pd\nt = ctx.read(\"totals\")\noutput(\"result\", pd.DataFrame([{\"n2\": int(t[\"n\"][0]) * 2}]))","parameters":[],"reads":["totals"]}`; W with `boom` and `{"language":"python","code":"raise ValueError(\"val boom\")","parameters":[],"reads":[]}` | Each ends with `200` |
| 2 | R with `double` and `{}` (note `Q1`); G with `Q1`; then R with `totals` and `{}` (note `Q2`); G with `Q2` | `Q1` is `ok` with `rows[0].n2` equal to twice `rows[0].n` of `Q2`; `Q2` was already finished when asked (its `finishedAt` is not later than `Q1`'s) |
| 3 | R with `boom` and `{}`; G with its id | `failed`, a `reason` that starts with `Code failed`, no rows |
| 4 | W with `reads_boom` and `{"language":"python","code":"output(\"result\", ctx.read(\"boom\"))","parameters":[],"reads":["boom"]}`; R with `reads_boom` and `{}`; G with its id | `failed` with `boom could not be calculated` |
| 5 | `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/A1/calculations/totals/results "${H[@]}" -d '{"parameters":{},"refresh":true}'` (note `Q3`); G with `Q3`; then R with `totals` and `{}` | `Q3` is not `Q2`; `ok` with a `finishedAt` later than `Q2`'s; the last R returns `Q3` |
| 6 | W with `slow` and `{"language":"python","code":"import time\nimport pandas as pd\ntime.sleep(3)\noutput(\"result\", pd.DataFrame([{\"v\": ctx.param(\"v\")}]))","parameters":[{"name":"v","type":"number"}],"reads":[]}`; then `for i in $(seq 1 40); do curl -s -o /dev/null -w '%{http_code} ' -X POST $T/analyses/A1/calculations/slow/results "${H[@]}" -d "{\"parameters\":{\"v\":$i}}" & done; wait; echo` | The line holds `200` at most 36 times and `429` at least 4 times |
| 7 | R with `slow` and `{"v":1}` (it returns the request already made; note its id); G with it | Ends `ok` with `rows[0].v` equal to 1 |
| 8 | W with `many` and `{"language":"python","code":"import pandas as pd\noutput(\"result\", pd.DataFrame({\"i\": list(range(500))}))","parameters":[],"reads":[]}`; R with `many` and `{}` (note `Q5`); G with `Q5`; then `curl -s "$T/analyses/A1/calculation-results/Q5/rows?offset=200&limit=50" "${H[@]}"` | `Q5` is `ok` with `"rowCount":500`; the window has 50 rows, the first with `"i":200` and the last with `"i":249` |
| 9 | W with `num` and `{"language":"python","code":"output(\"result\", 1)","parameters":[],"reads":[]}`; R with `num` and `{}`; G with its id | `failed` with `A calculation returns one table` |
| 10 | `curl -s -o /dev/null -w '%{http_code}' "$T/analyses/A1/calculation-results/Q5/rows?offset=0&limit=100000000" "${H[@]}"` | Prints `400` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE $T/analyses/A1 "${H[@]}"
```
