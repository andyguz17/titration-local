# Validation 04 · List the playbooks and read one, with their state for the Organization

Feature: `playbook-install-and-use` · Epic: `02-catalog-in-the-service` · Ticket: `04-catalog-endpoints`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300, HFS http://localhost:5470.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/health` prints `200`.

## Preconditions

- The slot's HFS holds the Northgate sample: `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5470/DiagnosticReport?_summary=count'` shows `"total"` above 0. When it shows 0, load it (safe to repeat; a second run prints `already loaded`; HIE of the slot is http://localhost:5471): `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use && env PATH=/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin pnpm --filter @titration/fhir-load load --hie http://localhost:5471`. Ready when the same count is above 0.
- Every step is read-only: nothing is installed, removed or written. Another validation may have `example-lab-reports-by-status` installed at the moment a step runs, so wherever its `state` is read, `ready` and `installed` are both right; `example-missing-data` can never be installed, so its state is always `missing`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: northgate-health' 'http://localhost:5462/playbooks?fresh=true'` | Last line `200`; the body is a JSON object with one property, `items`, a list |
| 2 | `curl -s -H 'X-Organization-Id: northgate-health' 'http://localhost:5462/playbooks?fresh=true' \| python3 -c "import json,sys; [print(p['id'], p['name'], p['state'], p['missingCount'], sep=' ; ') for p in json.load(sys.stdin)['items']]"` | Exactly two lines, in this order: `example-lab-reports-by-status ; Example: lab reports by status ; ready ; 0` (or `installed` in place of `ready`) and `example-missing-data ; Example: missing data ; missing ; 1` |
| 3 | `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5462/playbooks \| python3 -c "import json,sys; [print(sorted(p), p['topic'], p['version'], p['madeBy'], p['analyses']) for p in json.load(sys.stdin)['items']]"` | Two lines, each starting with `['analyses', 'id', 'madeBy', 'missingCount', 'name', 'state', 'topic', 'version']` and ending with `Examples 1.0.0 An example for local development 1` |
| 4 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5462/playbooks/example-missing-data` | Last line `200`; the body has `id` `example-missing-data`, `name` `Example: missing data`, `state` `missing`, `missingCount` 1, a `summary` that starts with `Example playbook.`, `questions` as a non-empty list of texts, and `installedAt` null |
| 5 | `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5462/playbooks/example-missing-data \| python3 -c "import json,sys; d=json.load(sys.stdin); print([(p['kind'], p['name']) for p in d['pieces']]); print([(sorted(r), r['state']) for r in d['requirements']]); print(all(p['line'] for p in d['pieces']), all(r['label'] and r['neededFor'] for r in d['requirements']))"` | First line: one or more `('analysis', …)` entries and then, last, `('guide', 'Guide for the Assistant')`. Second line: exactly one entry, `(['label', 'neededFor', 'state'], 'missing')`. Third line: `True True` |
| 6 | `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5462/playbooks/example-lab-reports-by-status \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['state'], d['missingCount'], d['installedAt']); print([r['state'] for r in d['requirements']]); print(d['pieces'][-1]['kind'], len(d['questions']))"` | First line: `ready 0 None`, or `installed 0` followed by an instant ending in `Z`. Second line: a non-empty list where every entry is `available`. Third line: `guide` and a number from 2 to 3 |
| 7 | `python3 -c "import json; print(json.load(open('/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration/playbooks-samples/example-missing-data/requirements.json'))[0]['dataRequirement']['type'])"`, then, with the type it prints in place of `TYPE`: `curl -s -H 'X-Tenant-ID: northgate-health' 'http://localhost:5470/TYPE?_summary=count'` | The answer of HFS shows `"total":0` (the thing step 5 calls missing is really not in the data) |
| 8 | `curl -s -w '\n%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5462/playbooks/no-such-playbook` | Last line `404`; the body has `"code":"playbook-not-found"` (spacing aside) |
| 9 | `curl -s -o /dev/null -w '%{http_code} ' http://localhost:5462/playbooks; curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/playbooks/example-missing-data` (both without the Organization header) | `400 400` |
| 10 | `curl -s -o /dev/null -w '%{http_code} ' -H 'X-Organization-Id: northgate-health' 'http://localhost:5462/playbooks?fresh=maybe'; curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' 'http://localhost:5462/playbooks?fresh=false'` | `400 200` |
| 11 | `curl -s http://localhost:5462/openapi/v1.json \| python3 -c "import json,sys; d=json.load(sys.stdin); print(d['paths']['/playbooks']['get']['operationId'], d['paths']['/playbooks/{id}']['get']['operationId'], sorted(d['components']['schemas']['PlaybookState']['enum']), sorted(d['components']['schemas']['RequirementState']['enum']))"` | `ListPlaybooks GetPlaybook ['installed', 'missing', 'ready', 'unchecked'] ['available', 'missing', 'unchecked']` |
| 12 | `grep -o -e 'ListPlaybooks' -e 'GetPlaybook' /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/apps/web/src/services/titration/openapi.gen.ts \| sort -u \| wc -l` (a generated file, written when the stack's web started; only this count is read) | `2` |
| 13 | `cd /home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use/services/titration && env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs dotnet test Titration.Tests -nologo --filter "FullyQualifiedName~Titration.Tests.Playbooks.PlaybookCatalogEndpointTests\|FullyQualifiedName~Titration.Tests.Playbooks.PlaybooksOpenApiTests" --logger "console;verbosity=normal" 2>&1 \| grep -E "^\s*(Passed\|Failed) \|error [A-Z]+[0-9]+\|Failed:"` (if it ends with a file-lock build error `MSB3026`, `MSB3027` or `CS2012`, run it once more) | No line starts with `Failed ` and none has `error`; the summary shows `Failed: 0`; among the passed tests are `The_order_is_by_name_not_by_id`, `A_playbook_whose_data_cannot_be_checked_is_unchecked_and_the_answer_is_still_200`, `A_missing_requirement_wins_over_one_that_could_not_be_checked`, `Fresh_checks_the_data_again`, `Each_Organization_gets_the_state_of_its_own_data`, `Without_SamplesPath_the_list_is_empty`, `Each_read_logs_the_Organization_and_what_was_answered` and `Document_names_the_catalog_actions_and_their_schemas` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). The steps wrote nothing.

```sh
nothing
```
