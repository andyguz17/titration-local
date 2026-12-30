# Validation 01 · What the draft needs from the data, worked out

Feature: `playbook-studio` · Epic: `05-about-and-publish` · Ticket: `01-derived-requirements`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5762/playbooks` prints `200`.

## Preconditions

- The local Organization is `northgate-health`; its loaded data holds laboratory reports (`DiagnosticReport`) and patients. No analysis is seeded: this validation makes its own views, analysis and drafts, with names that carry a timestamp, and removes what can be removed.
- Inside the table a pipe is written `\|`; type it as a plain pipe.
- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- Run every command in one shell session. Type this preamble once:

```sh
T=http://localhost:5762
W=/home/andres/Helios/titration/.claude/worktrees/playbook-studio
TS=$(date +%s); VR=val0501r_$TS; VP=val0501p_$TS; D=$(mktemp -d)
H=(-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'); X=(-H 'X-Organization-Id: other-organization' -H 'Content-Type: application/json')
field() { python3 -c "import json,sys; d=json.load(sys.stdin); print($1)"; }
reqs() { curl -s $T/playbook-drafts/$1/requirements "${H[@]}" | field "d['checked'], [(i['dataRequirement']['type'], i['met'], i['note'], bool(i['label'].strip()), bool(i['neededFor'].strip())) for i in d['items']]"; }
```

- Fixture, in this order ("poll" means repeat every second until no status is `queued` or `running`; it has timed out only when the service stops answering):
  - F1, a view of laboratory reports: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/views "${H[@]}" -H "Idempotency-Key: $VR" -d '{"definition":{"resourceType":"ViewDefinition","name":"'$VR'","description":"One row per report: its status and when it was issued","resource":"DiagnosticReport","select":[{"column":[{"name":"report_id","path":"id","type":"id","description":"The report id of the row"},{"name":"status","path":"status","type":"code","description":"The status of the row"},{"name":"issued_at","path":"issued","type":"instant","description":"The issued at of the row"}]}]}}'` ends with `201`.
  - F2, a view of patients: the same with `Idempotency-Key: $VP` and `-d '{"definition":{"resourceType":"ViewDefinition","name":"'$VP'","description":"One row per patient: the recorded gender","resource":"Patient","select":[{"column":[{"name":"patient_id","path":"id","type":"id","description":"The patient id of the row"},{"name":"gender","path":"gender","type":"code","description":"The gender of the row"}]}]}}'` ends with `201`.
  - F3, the analysis: `curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"Validation 05-01 '$TS'","conversationId":"val-05-01-'$TS'","origin":{"kind":"assistant"}}' | field "d['id']"`; keep the printed id as `A` (`A=<id>`).
  - F4: `curl -s -o /dev/null -w '%{http_code}\n' -X PUT $T/analyses/$A/calculations/by_status "${H[@]}" -d '{"language":"sql","code":"select status, count(*) as n from '$VR' group by status order by n desc","parameters":[],"reads":[]}'` prints `200`.
  - F5: `Q=$(curl -s -X POST $T/analyses/$A/calculations/by_status/results "${H[@]}" -d '{"parameters":{}}' | field "d['id']")`; poll `curl -s "$T/analyses/$A/calculation-results?ids=$Q" "${H[@]}"` until its `status` is `ok`.
  - F6: `curl -s -o /dev/null -w '%{http_code}\n' -X PUT $T/analyses/$A/page "${H[@]}" -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"Validation 05-01\"><Stat label=\"Total\" value=\"1\" /></AnalysisPage>;\n}\n","change":"First draft"}'` prints `200`.
  - F7, the draft with the analysis: `DR=$(curl -s -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"val-05-01-'$TS'","analysisId":"'$A'"}' | field "d['id']")`.
  - F8, a draft with no piece: `DE=$(curl -s -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"val-05-01-empty-'$TS'"}' | field "d['id']")`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w '%{http_code}\n' $T/playbook-drafts/$DR/requirements "${H[@]}"; reqs $DR` | `200`; then `True` and a list with exactly one entry: `('DiagnosticReport', True, None, True, True)` |
| 2 | `curl -s $T/playbook-drafts/$DR/requirements "${H[@]}" \| field "sorted(d['items'][0]['dataRequirement']['mustSupport']), d['items'][0]['label']"` | The list holds `issued` and `status`; the label is words a person reads: it has no `/`, no `http` and is not `DiagnosticReport` alone |
| 3 | `reqs $DE` | `True []` |
| 4 | `curl -s -o /dev/null -w '%{http_code}\n' -X PUT $T/analyses/$A/calculations/patients "${H[@]}" -d '{"language":"sql","code":"select gender, count(*) as n from '$VP' group by gender","parameters":[],"reads":[]}'; reqs $DR` | `200`; then `True` and two entries in this order: `('DiagnosticReport', True, None, True, True)`, `('Patient', True, None, True, True)` |
| 5 | `curl -s -o $D/pb.bin $T/playbook-drafts/$DR/download "${H[@]}"; python3 -c "import io,json,sys,zipfile,tarfile; b=open('$D/pb.bin','rb').read(); z=zipfile.ZipFile(io.BytesIO(b)) if zipfile.is_zipfile(io.BytesIO(b)) else None; t=None if z else tarfile.open(fileobj=io.BytesIO(b)); n=[x for x in (z.namelist() if z else t.getnames()) if x.endswith('requirements.json')][0]; r=json.loads(z.read(n) if z else t.extractfile(n).read()); print([(i['dataRequirement']['type'], sorted(i.keys())) for i in r])"` | `[('DiagnosticReport', ['dataRequirement', 'label', 'neededFor']), ('Patient', ['dataRequirement', 'label', 'neededFor'])]` (the file is the same list, with no `met` and no `note`) |
| 6 | `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/analyses/$A/calculations/patients "${H[@]}"; reqs $DR` | A code that starts with `2`; then `True` and exactly one entry again, `('DiagnosticReport', True, None, True, True)` |
| 7 | `curl -s -w ' %{http_code}\n' $T/playbook-drafts/$DR/requirements "${X[@]}"` | Every call with the other Organization ends in `400` with code `invalid_organization`: this stack configures one Organization only, and an unknown one is refused before anything is read (isolation between Organizations is covered by the persistence tests). |
| 8 | `curl -s -w ' %{http_code}\n' $T/playbook-drafts/no-such-draft/requirements "${H[@]}"` | Ends in ` 404`; the body has `draft_not_found` |
| 9 | `curl -s $T/openapi/v1.json \| python3 -c "import sys; print('GetPlaybookDraftRequirements' in sys.stdin.read())"` | `True` |
| 10 | `cd $W/services/titration && PRE dotnet test --filter "FullyQualifiedName~PlaybookDraftRequirements" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | One `Passed!` line whose `Total:` is 6 or more, no `Failed!`, no `No test matches` (these tests cover what a healthy stack cannot show: a requirement the data does not meet with its note, data that could not be asked, a report adding nothing, an analysis whose reads cannot be followed, the file loading with the format reader, another Organization) |

Step 10 builds the .NET solution and starts its own throwaway containers (Docker must be running): the orchestrator does not run it beside another validation that builds the .NET solution. It may take up to ten minutes; it has timed out only after that.

Acceptance covered: 1 by steps 1 and 2; 2 by steps 4 and 6; 3 by step 3; 5 by step 5; 6 by steps 7 and 8; 8 by step 9; 4 and 7 by step 10.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Run it also after a failed step. The two views stay in the Organization's data: nothing in the product removes a view, their names are unique to this run and no other validation reads them.

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbook-drafts/$DR "${H[@]}"
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbook-drafts/$DE "${H[@]}"
curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["val-05-01-'$TS'"]}'
rm -rf $D
```
