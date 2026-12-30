# Validation 02 · Rename in the analysis header

Feature: `saved-analysis-origin-and-name` · Epic: `04-rename-by-hand` · Ticket: `02-rename-in-header`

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
T=http://localhost:5962; TS=$(date +%s); K="val-0402-$TS"; N="Validation 0402 $TS"
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'Content-Type: application/json')
field() { python3 -c "import json,sys; d=json.load(sys.stdin); print($1)"; }
code() { curl -s -o /dev/null -w '%{http_code}\n' "$@" "${H[@]}"; }
pg() { code -X PUT $T/analyses/$1/page -H "X-Turn-Id: $K-$2" -d '{"source":"export default function Page() { return <p>'$2'</p>; }","change":"Page '$2'"}'; }
V=val0402p_$TS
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
- Then, `sh`: `C1=$(copy "$N trend" c1 | field "d['id']"); save $C1; C2=$(copy "$N ward" c2 | field "d['id']"); save $C2`. Both printed `201`.
- Before the browser steps: `pnpm --filter @helios/ui build` was run by the orchestrator (the web serves the package's build).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5974, go to Library, open `<N> ward`; double click the title in the header | A text box with the accessible name `Name of the analysis` holds `<N> ward` |
| 2 | Type `<N> by ward` over it and press Enter | The box is gone; the header's title is `<N> by ward` |
| 3 | `sh` `get $C2 "d['title'], d['titleSetBy']"`; reload the page | `('<N> by ward', 'person')`; the header still shows `<N> by ward` |
| 4 | Double click the title, type `<N> TREND` and press Enter | The box stays with `<N> TREND`; under it the text `Another analysis from this playbook already has that name.` |
| 5 | Press Escape; `sh` `get $C2 "d['title']"` | The header's title is `<N> by ward`; `<N> by ward` |
| 6 | Double click the title, clear the box and press Enter; then double click, press Enter without typing; with browser_network_requests count the `PUT` requests to a path ending `/title` since step 5 | The title is `<N> by ward` both times; `0` requests |
| 7 | Go to Library | Rows `<N> by ward` and `<N> trend`; no row `<N> ward` |
| 8 | `sh` `name $C2 "x" assistant \| tail -c 5` | ` 409` |
| 9 | `sh` `C3=$(copy "$N draft" c3 \| field "d['id']"); name $C3 "$N held" \| tail -c 5; C4=$(copy "$N other" c4 \| field "d['id']"); name $C4 "$N held" \| tail -c 5; save $C4; save $C3` | ` 200`; ` 200`; `201`; `409` |
| 10 | Check the browser console messages | No error-level message |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Run it also after a failed step. The analyses of this run stay; their names carry this run's timestamp.

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbooks/$P/install "${H[@]}"
```
