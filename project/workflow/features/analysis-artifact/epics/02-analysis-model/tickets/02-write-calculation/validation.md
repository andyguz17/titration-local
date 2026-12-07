# Validation 02 · Write a calculation

Feature: `analysis-artifact` · Epic: `02-analysis-model` · Ticket: `02-write-calculation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- C1, a page analysis: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VAL e02t02","conversationId":"val-e02t02","origin":{"kind":"assistant"}}'` Note `id` as `A1`.
- V1, a view to read: `curl -s $T/analyses/views "${H[@]}"`; note the name of the first view listed as `V1`.
- W, write a calculation named `<n>` with body `<b>`: `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A1/calculations/<n> "${H[@]}" -d '<b>'`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | W with `totals` and `{"language":"sql","code":"select count(*) as n from V1","parameters":[],"reads":[]}` | Ends with `200`; the body has `"name":"totals"` and `"revision":1` |
| 2 | `curl -s $T/analyses/A1 "${H[@]}"` | `"revision":1` and one calculation named `totals` with language `sql` |
| 3 | W with `bad1` and code `delete from V1`; then `bad2` with `select 1 as a; select 2 as b`; then `bad3` with `pragma table_info(V1)`; then `bad4` with `attach database 'x' as y` (other fields as in step 1) | Each ends with `422`, has `calculation_rejected` and the text `Only one read query is accepted.` |
| 4 | W with `cte` and code `with t as (select * from V1) select count(*) as n from t` | Ends with `200` |
| 5 | W with `p1` and code `select count(*) as n from V1 where :service = :service`, `parameters` empty | Ends with `422`; a problem names `service` |
| 6 | The same with `"parameters":[{"name":"service","type":"text"}]` | Ends with `200` |
| 7 | W with `nov` and code `select count(*) as n from no_such_view_xyz` | Ends with `422` with `There is no view named no_such_view_xyz.` |
| 8 | `curl -s -o /dev/null -w '%{http_code}' -X PUT $T/analyses/A1/calculations/Bad-Name "${H[@]}" -d '{"language":"sql","code":"select 1 as a","parameters":[],"reads":[]}'` | Prints `400` |
| 9 | W with `reader` and `{"language":"python","code":"output(\"result\", ctx.read(\"totals\"))","parameters":[],"reads":["totals"]}`; then `curl -s -w '\n%{http_code}\n' -X DELETE $T/analyses/A1/calculations/totals "${H[@]}"` | The write ends with `200`; the delete ends with `409` with `calculation_in_use` and `reader` |
| 10 | Delete `reader`, then delete `totals` (same command) | Both print `204` |
| 11 | `curl -s $T/analyses/A1 "${H[@]}"` | No calculation named `bad1`, `bad2`, `bad3`, `bad4`, `p1` was stored twice, and none named `nov`; `totals` and `reader` are gone |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE $T/analyses/A1 "${H[@]}"
```
