# Validation 02 · Siblings never share a name

Feature: `saved-analysis-origin-and-name` · Epic: `03-self-naming` · Ticket: `02-sibling-names`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:5962/playbooks` prints `200`.

## Preconditions

- No model is used in the steps marked `sh`. Everything is made through titration's routes, in one shell session. Inside the table a pipe is written `\|`; type it as a plain pipe.
- Type this preamble once. It publishes and installs a playbook of this run's own (version 1.0.0, one analysis) and defines the helpers. The line before last prints `1.0.0 True`; the last prints the playbook's name. Anything else is a fail of step 0.

```sh
T=http://localhost:5962; TS=$(date +%s); K="val-0302-$TS"; N="Validation 0302 $TS"
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'Content-Type: application/json')
field() { python3 -c "import json,sys; d=json.load(sys.stdin); print($1)"; }
code() { curl -s -o /dev/null -w '%{http_code}\n' "$@" "${H[@]}"; }
pg() { code -X PUT $T/analyses/$1/page -H "X-Turn-Id: $K-$2" -d '{"source":"export default function Page() { return <p>'$2'</p>; }","change":"Page '$2'"}'; }
V=val0302p_$TS
code -X POST $T/analyses/views -H "Idempotency-Key: $V" -d '{"definition":{"resourceType":"ViewDefinition","name":"'$V'","description":"One row per patient: the recorded gender","resource":"Patient","select":[{"column":[{"name":"patient_id","path":"id","type":"id","description":"The patient id of the row"},{"name":"gender","path":"gender","type":"code","description":"The gender of the row"}]}]}}'
A=$(curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"'"$N"' source","conversationId":"'$K'","origin":{"kind":"assistant"}}' | field "d['id']")
pg $A one
code -X PUT $T/analyses/$A/calculations/total -H "X-Turn-Id: $K-one" -d '{"language":"sql","code":"select gender, count(*) as n from '$V' group by gender","parameters":[],"reads":[]}'
Q=$(curl -s -X POST $T/analyses/$A/calculations/total/results "${H[@]}" -d '{"parameters":{}}' | field "d['id']")
for i in $(seq 60); do curl -s "$T/analyses/$A/calculation-results?ids=$Q" "${H[@]}" | grep -q '"status":"ok"' && break; sleep 2; done
D=$(curl -s -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"'$K'","analysisId":"'$A'"}' | field "d['id']")
code -X PUT $T/playbook-drafts/$D/guide -d '{"sections":[{"key":"when-to-use","entries":[{"id":"fits","text":"When someone asks for the validation total."}]}]}'
code -X PATCH $T/playbook-drafts/$D/about -d '{"name":"'"$N"'","topic":"Validation","purpose":"Checks analysis names.","questions":["'"$N"' question?"]}'
curl -s -X POST $T/playbook-drafts/$D/publish "${H[@]}" | field "d['version'], d['installed']" | tr -d "(),'"
P=$(curl -s $T/playbook-drafts/$D "${H[@]}" | field "d['playbookId']"); AN=$(curl -s $T/playbooks/$P/guide "${H[@]}" | field "d['analyses'][0]['name']"); echo "$N"
copy() { curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"'"$1"'","conversationId":"'$K'-'$2'","origin":{"kind":"playbook","playbook":"'$P'","analysis":"'$AN'"}}'; }
save() { curl -s -o /dev/null -w '%{http_code}\n' -X PUT $T/analyses/$1/library "${H[@]}"; }
name() { curl -s -w ' %{http_code}\n' -X PUT $T/analyses/$1/title "${H[@]}" -d '{"title":"'"$2"'","setBy":"'${3:-person}'"}'; }
get() { curl -s $T/analyses/$1 "${H[@]}" | field "$2"; }
```
- Then, `sh`: `C1=$(copy "$N Trend" c1 | field "d['id']"); save $C1; C2=$(copy "$N by ward" c2 | field "d['id']")`. `save` printed `201`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `sh` `name $C2 "  $(echo "$N trend" \| tr a-z A-Z)  "`; `get $C2 "d['title']"` | Ends in ` 409`; the body has `"code":"title_taken"` and a `taken` list holding `<N> Trend`; `<N> by ward` |
| 2 | `sh` `name $C2 "$N trend" assistant \| tail -c 5`; `name $C1 "$N Trend" \| tail -c 5` | ` 409`; ` 200` |
| 3 | `sh` `copy "$N Trend" c3 \| head -c 300`; `C3=$(copy "$N weekend" c3 \| field "d['id']"); echo ${#C3}` | A body with `title_taken`; a length above 0 |
| 4 | `sh` `name $C3 "$N by ward" \| tail -c 5`; `save $C2`; `save $C3`; `get $C3 "d['inLibrary']"` | ` 200` (the sibling of that name is a draft); `201`; `409`; `False` |
| 5 | `sh` `name $C3 "$N weekend" \| tail -c 5`; `save $C3` | ` 200`; `201` |
| 6 | `sh` `C4=$(copy "$N race" c4 \| field "d['id']"); C5=$(copy "$N race" c5 \| field "d['id']"); save $C4 & save $C5 & wait` | Two lines: one `201` and one `409` |
| 7 | `sh` `F=$(curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"'"$N"' Trend","conversationId":"'$K'-f","origin":{"kind":"assistant"}}' \| field "d['id']"); pg $F one; save $F` | `200`; `201` |
| 8 | `sh` `curl -s $T/analyses/$C1 -H 'X-Organization-Id: another-organization' -H 'X-User-Id: maya' -o /dev/null -w '%{http_code}\n'` | `404` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Run it also after a failed step. The analyses of this run stay; their names carry this run's timestamp.

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbooks/$P/install "${H[@]}"
```
