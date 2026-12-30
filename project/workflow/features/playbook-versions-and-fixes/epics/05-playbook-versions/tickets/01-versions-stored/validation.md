# Validation 01 · Versions stored, the draft stays editable

Feature: `playbook-versions-and-fixes` · Epic: `05-playbook-versions` · Ticket: `01-versions-stored`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600, mcp http://localhost:5760.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:5762/playbooks` prints `200`.

## Preconditions

- No model is used. Everything is made through titration's routes, in one shell session. Inside the table a pipe is written `\|`; type it as a plain pipe.
- Type this preamble once. It makes a publishable draft: one view, one analysis with a page and a calculation that reads the view and ran, a written Guide, a purpose and one question.

```sh
T=http://localhost:5762; TS=$(date +%s); K="val-0501-$TS"; N="Validation 05-01 $TS"
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'Content-Type: application/json')
field() { python3 -c "import json,sys; d=json.load(sys.stdin); print($1)"; }
code() { curl -s -o /dev/null -w '%{http_code}\n' "$@" "${H[@]}"; }
draft() { curl -s $T/playbook-drafts/$D "${H[@]}" | field "$1"; }
page() { code -X PUT $T/analyses/$A/page -H "X-Turn-Id: $K-$1" -d '{"source":"export default function Page() { return <p>'$1'</p>; }","change":"Page '$1'"}'; }
V=val0501p_$TS
code -X POST $T/analyses/views -H "Idempotency-Key: $V" -d '{"definition":{"resourceType":"ViewDefinition","name":"'$V'","description":"One row per patient: the recorded gender","resource":"Patient","select":[{"column":[{"name":"patient_id","path":"id","type":"id","description":"The patient id of the row"},{"name":"gender","path":"gender","type":"code","description":"The gender of the row"}]}]}}'
A=$(curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"'"$N"' analysis","conversationId":"'$K'","origin":{"kind":"assistant"}}' | field "d['id']")
page one
code -X PUT $T/analyses/$A/calculations/total -H "X-Turn-Id: $K-one" -d '{"language":"sql","code":"select gender, count(*) as n from '$V' group by gender","parameters":[],"reads":[]}'
Q=$(curl -s -X POST $T/analyses/$A/calculations/total/results "${H[@]}" -d '{"parameters":{}}' | field "d['id']")
for i in $(seq 60); do curl -s "$T/analyses/$A/calculation-results?ids=$Q" "${H[@]}" | grep -q '"status":"ok"' && break; sleep 2; done
D=$(curl -s -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"'$K'","analysisId":"'$A'"}' | field "d['id']")
guide() { code -X PUT $T/playbook-drafts/$D/guide -d '{"sections":[{"key":"when-to-use","entries":[{"id":"fits","text":"'"$1"'"}]}]}'; }
guide "When someone asks for the validation total."
code -X PATCH $T/playbook-drafts/$D/about -d '{"name":"'"$N"'","topic":"Validation","purpose":"Checks playbook versions.","questions":["'"$N"' question?"]}'
curl -s $T/playbook-drafts/$D/publish-checks "${H[@]}" | field "d['ready']"
```

The last line prints `True`; the view line printed `201` and every other `code` line printed `200` (the analysis `201` is not printed: it is read into `A`). Anything else is a fail of step 0.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `code -X PUT $T/playbook-drafts/$D/what-changed -d '{"text":"Too early"}'`; `draft "d['nextVersion'], d['unpublishedChanges'], d['changes'], d['newestVersion']"`; `curl -s $T/playbook-drafts/$D/versions "${H[@]}" \| field "d['items'], d['publications']"` | `409`; `('1.0.0', False, [], None)`; `([], [])` |
| 2 | `curl -s -X POST $T/playbook-drafts/$D/publish "${H[@]}" \| field "d['version'], d['installed']"`; `P=$(draft "d['playbookId']")`; `draft "d['status'], d['version'], d['newestVersion'], d['installedVersion'], d['nextVersion'], d['unpublishedChanges'], d['changes'], d['whatChanged']"` | `('1.0.0', True)`; then `('published', '1.0.0', '1.0.0', '1.0.0', '1.1.0', False, [], '')` |
| 3 | `draft "[(p['version'] == p['publishedVersion'], p['changed']) for p in d['pieces'] if p['kind']=='analysis']"`; `V1=$(draft "[p['version'] for p in d['pieces'] if p['kind']=='analysis'][0]")` | `[(True, False)]` |
| 4 | `curl -s $T/playbook-drafts/$D/versions "${H[@]}" \| field "[(i['version'], i['whatChanged'], i['published'], i['installed'], i['notPublished']) for i in d['items']], [(p['version'], p['installed']) for p in d['publications']]"` | `([('1.0.0', 'First published', True, True, False)], [('1.0.0', True)])` |
| 5 | `page two`; `draft "d['unpublishedChanges'], [(c['part'], c['change']) for c in d['changes']], d['whatChanged'], [(int(p['version']) > int(p['publishedVersion']), p['changed']) for p in d['pieces'] if p['kind']=='analysis']"` | `200`; then `(True, [('analysis', 'changed')], 'Changed <N> analysis', [(True, True)])` with N the name of the preamble |
| 6 | `curl -s $T/playbook-drafts/$D/versions "${H[@]}" \| field "[(i['version'], i['notPublished'], i['published'], i['installed']) for i in d['items']]"` | `[('1.1.0', True, False, False), ('1.0.0', False, True, True)]` |
| 7 | `AN=$(curl -s $T/playbooks/$P/guide "${H[@]}" \| field "d['analyses'][0]['name']"); curl -s $T/playbooks/$P/analyses/$AN/page "${H[@]}" \| field "'one' in d['source'], 'two' in d['source']"`; `curl -s $T/playbooks/installed "${H[@]}" \| field "[p['version'] for p in d['items'] if p['id']=='$P']"` | `(True, False)`; `['1.0.0']` |
| 8 | `guide "When someone asks for the total, changed."`; `code -X PATCH $T/playbook-drafts/$D/about -d '{"purpose":"Checks playbook versions, changed."}'`; `code -X PUT $T/playbook-drafts/$D/working-notes -d '{"text":"# Working notes\n\nChanged."}'`; `draft "[c['part'] for c in d['changes']], d['playbookId'] == '$P'"` | `200` three times; `(['analysis', 'guide', 'about', 'notes'], True)` |
| 9 | `guide "When someone asks for the validation total."`; `code -X PATCH $T/playbook-drafts/$D/about -d '{"purpose":"Checks playbook versions."}'`; `draft "[c['part'] for c in d['changes']]"` | `200` twice; `['analysis', 'notes']` |
| 10 | `code -X PUT $T/playbook-drafts/$D/what-changed -d '{"text":"Page two of the validation"}'`; `draft "d['whatChanged']"`; `curl -s $T/playbook-drafts/$D/versions "${H[@]}" \| field "d['items'][0]['whatChanged']"`; `code -X PUT $T/playbook-drafts/$D/what-changed -d '{"text":" "}'` | `200`; `Page two of the validation` twice; `400` |
| 11 | `curl -s $T/playbook-drafts/$D/versions/1.0.0 "${H[@]}" \| field "d['version'], d['purpose'], [p['version'] for p in d['pieces']] == ['$V1']"`; `curl -s $T/playbook-drafts/$D/versions/1.0.0/guide "${H[@]}" \| field "'validation total' in str(d)"`; `curl -s $T/playbook-drafts/$D/versions/1.0.0/files "${H[@]}" \| field "'playbook.json' in [f['path'] for f in d['files']]"`; `curl -s $T/playbook-drafts/$D/versions/1.0.0/files/playbook.json "${H[@]}" \| field "'\"version\": \"1.0.0\"' in d['content']"` | `('1.0.0', 'Checks playbook versions.', True)`; `True`; `True`; `True` |
| 12 | `code $T/playbook-drafts/$D/versions/9.9.9`; `code $T/playbook-drafts/$D/versions/1.1.0`; `curl -s $T/playbook-drafts/$D/versions/9.9.9 "${H[@]}" \| field "d['code']"` | `404`; `404`; `version_not_found` |
| 13 | `B=$(curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"'"$N"' second","conversationId":"'$K'","origin":{"kind":"assistant"}}' \| field "d['id']"); draft "[(c['part'], c['change']) for c in d['changes'] if c['id']=='$B']"`; `code -X DELETE $T/playbook-drafts/$D/pieces/analysis/$B`; `draft "[c['id'] for c in d['changes'] if c['id']=='$B']"` | `[('analysis', 'added')]`; `200`; `[]` |
| 14 | `curl -s -X DELETE $T/playbook-drafts/$D "${H[@]}" \| field "d['code']"`; `curl -s $T/playbook-drafts "${H[@]}" \| field "[x['id'] for x in d['items'] if x['id']=='$D']"` | `draft_published`; `[]` |
| 15 | `code -X PATCH $T/playbook-drafts/$D/about -d '{"name":"'"$N"' renamed"}'`; `draft "d['playbookId'] == '$P'"`; `curl -s -o /dev/null -w '%{http_code}\n' -H 'X-Organization-Id: other-organization' -H 'X-User-Id: maya' $T/playbook-drafts/$D/versions` | `200`; `True`; `400` or `404`, never `200` (this stack knows one Organization; scoping between two is covered by the service's tests) |
| 16 | `curl -s $T/openapi/v1.json \| python3 -c "import sys; t=sys.stdin.read(); print(all(n in t for n in ['ListPlaybookVersions','GetPlaybookVersion','WritePlaybookWhatChanged']))"` | `True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Run it also after a failed step. The view made for this run stays (views created for validation are not deleted). The published playbook stays in the catalog, not installed: deleting one is not part of this feature, and its name carries this run's timestamp.

```sh
code -X DELETE $T/playbooks/$P/install
code -X POST $T/analyses/pages/delete-by-conversation -d '{"conversationIds":["'$K'"]}'
```
