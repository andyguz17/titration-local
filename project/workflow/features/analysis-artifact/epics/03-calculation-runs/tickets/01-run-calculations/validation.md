# Validation 01 · Ask for a calculation and read its result

Feature: `analysis-artifact` · Epic: `03-calculation-runs` · Ticket: `01-run-calculations`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- C1, a page analysis: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VAL e03t01","conversationId":"val-e03t01","origin":{"kind":"assistant"}}'` Note `id` as `A1`.
- V1, a view to read: `curl -s $T/analyses/views "${H[@]}"`; note the name of the first view listed as `V1`.
- W, write a calculation named `<n>` with body `<b>`: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A1/calculations/<n> "${H[@]}" -d '<b>'`
- R, ask for `<n>` with parameters `<p>`: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/A1/calculations/<n>/results "${H[@]}" -d '{"parameters":<p>}'`
- G, read results `<ids>`: `curl -s "$T/analyses/A1/calculation-results?ids=<ids>" "${H[@]}"`; repeat every second, at most 60 times, until no status is `queued` or `running`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | W with `totals` and `{"language":"sql","code":"select count(*) as n from V1","parameters":[],"reads":[]}`; W with `echo` and `{"language":"sql","code":"select :label as label, count(*) as n from V1","parameters":[{"name":"label","type":"text"}],"reads":[]}`; W with `day` and `{"language":"sql","code":"select :d as d","parameters":[{"name":"d","type":"date"}],"reads":[]}` | Each ends with `200` |
| 2 | R with `totals` and `{}`; note `id` as `Q1`; then G with `Q1` | R ends with `200`; G ends with status `ok`, `"rowCount":1`, a number in `rows[0].n` and a `dataAsOf`; note `finishedAt` as `F1` |
| 3 | R with `totals` and `{}` again | Ends with `200`; the `id` is `Q1` and `finishedAt` is `F1` |
| 4 | R with `echo` and `{"label":"two"}` (note `Q2`), R with `echo` and `{"label":"x; drop table y; --"}` (note `Q3`); G with `Q2,Q3` | `Q2` and `Q3` differ; both `ok`; the labels are `two` and `x; drop table y; --` in that order |
| 5 | R with `echo` and `{}`; R with `echo` and `{"label":"a","other":1}`; R with `day` and `{"d":"tomorrow"}` | Each ends with `422` with `parameters_rejected`, naming `label`, `other` and `d` |
| 6 | R with `day` and `{"d":"2026-07-01"}`; G with its id | `ok` with `rows[0].d` equal to `2026-07-01` |
| 7 | W with `totals` and code `select count(*) + 1 as n from V1`; R with `totals` and `{}` (note `Q4`); G with `Q4` | `Q4` is not `Q1`; `ok`; `rows[0].n` is one more than in step 2 |
| 8 | `curl -s -o /dev/null -w '%{http_code}' -X POST $T/analyses/A1/calculations/totals/results -H 'X-Organization-Id: another-organization' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json' -d '{"parameters":{}}'` | A status that is not `200` |
| 9 | R with `nothing_here` and `{}` | Ends with `404` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE $T/analyses/A1 "${H[@]}"
```
