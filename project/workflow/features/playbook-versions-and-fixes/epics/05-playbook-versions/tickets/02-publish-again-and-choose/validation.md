# Validation 02 · Publish again, and publish a chosen version

Feature: `playbook-versions-and-fixes` · Epic: `05-playbook-versions` · Ticket: `02-publish-again-and-choose`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600, mcp http://localhost:5760.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' http://localhost:5762/playbooks` prints `200`.

## Preconditions

- No model is used. Everything is made through titration's routes, in one shell session. Inside the table a pipe is written `\|`; type it as a plain pipe.
- Type the preamble of `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/epics/05-playbook-versions/tickets/01-versions-stored/validation.md` (the code block under Preconditions) with its first line replaced by the one below, so this run has its own playbook. Its last line prints `True`.

```sh
T=http://localhost:5762; TS=$(date +%s); K="val-0502-$TS"; N="Validation 05-02 $TS"
```

- Then add:

```sh
pub() { curl -s -w ' %{http_code}\n' -X POST $T/playbook-drafts/$D/$1 "${H[@]}"; }
inst() { curl -s $T/playbooks/installed "${H[@]}" | field "[p['version'] for p in d['items'] if p['id']=='$P']"; }
shown() { curl -s $T/playbooks/$P/analyses/$AN/page "${H[@]}" | field "[w for w in ('one','two','three') if '<p>'+w+'</p>' in d['source']]"; }
copy() { curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"'"$N"' copy '$1'","conversationId":"'$K'-use","origin":{"kind":"playbook","playbook":"'$P'","analysis":"'$AN'"}}' | field "d['id']"; }
origin() { curl -s $T/analyses/$1 "${H[@]}" | field "d['origin']['version'], [w for w in ('one','two') if '<p>'+w+'</p>' in str(d['page'])]"; }
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pub publish \| sed 's/ [0-9]*$//' \| field "d['version'], d['installed'], d.get('previousVersion')"`; `P=$(draft "d['playbookId']"); AN=$(curl -s $T/playbooks/$P/guide "${H[@]}" \| field "d['analyses'][0]['name']"); C1=$(copy 1); origin $C1` | `('1.0.0', True, None)`; `('1.0.0', ['one'])` |
| 2 | `pub publish` | Ends in ` 409`; the body has `"code":"nothing_to_publish"` |
| 3 | `page two`; `code -X PUT $T/playbook-drafts/$D/what-changed -d '{"text":"Page two"}'`; `pub publish \| head -c 400` | `200`; `200`; a body with `"version":"1.1.0"`, `"installed":true`, `"previousVersion":"1.0.0"`, ending in ` 200` |
| 4 | `draft "d['version'], d['newestVersion'], d['installedVersion'], d['nextVersion'], d['unpublishedChanges'], d['whatChanged']"`; `curl -s $T/playbook-drafts/$D/versions "${H[@]}" \| field "[(i['version'], i['whatChanged'], i['published'], i['installed']) for i in d['items']], [p['version'] for p in d['publications']]"` | `('1.1.0', '1.1.0', '1.1.0', '1.2.0', False, '')`; `([('1.1.0', 'Page two', True, True), ('1.0.0', 'First published', False, False)], ['1.0.0', '1.1.0'])` |
| 5 | `inst; shown; curl -s $T/playbooks/$P/guide "${H[@]}" \| field "d['version']"; C2=$(copy 2); origin $C2; origin $C1` | `['1.1.0']`; `['two']`; `1.1.0`; `('1.1.0', ['two'])`; `('1.0.0', ['one'])` |
| 6 | `curl -s $T/playbooks/$P "${H[@]}" \| field "d['version'], d['state'], d['draftId'] == '$D', d['conversationId'] == '$K'"`; `curl -s $T/playbooks/lab-reports-by-status "${H[@]}" \| field "d['draftId'], d['conversationId']"` | `('1.1.0', 'installed', True, True)`; `(None, None)` |
| 7 | `pub versions/1.0.0/publish \| head -c 400`; `draft "d['version'], d['installedVersion'], d['newestVersion'], d['nextVersion'], d['unpublishedChanges']"`; `inst; shown` | A body with `"version":"1.0.0"` and `"previousVersion":"1.1.0"`, ending in ` 200`; `('1.0.0', '1.0.0', '1.1.0', '1.2.0', False)`; `['1.0.0']`; `['one']` |
| 8 | `curl -s $T/playbook-drafts/$D/versions "${H[@]}" \| field "[(i['version'], i['published'], i['installed'], i['notPublished']) for i in d['items']], len(d['publications'])"`; `curl -s $T/analyses/$A "${H[@]}" \| field "'<p>two</p>' in str(d['page'])"` | `([('1.1.0', False, False, False), ('1.0.0', True, True, False)], 3)`; `True` (the working analysis was not taken back) |
| 9 | `pub versions/1.0.0/publish`; `pub versions/9.9.9/publish`; `pub publish` | ` 409` with `"code":"version_already_published"`; ` 404` with `"code":"version_not_found"`; ` 409` with `"code":"nothing_to_publish"` |
| 10 | `page three`; `code -X PATCH $T/playbook-drafts/$D/about -d '{"purpose":""}'`; `pub publish`; `inst`; `draft "d['unpublishedChanges'], d['newestVersion']"` | `200`; `200`; ` 409` with `"code":"no_purpose"`; `['1.0.0']`; `(True, '1.1.0')` |
| 11 | `code -X PATCH $T/playbook-drafts/$D/about -d '{"purpose":"Checks playbook versions."}'`; `for i in 1 2 3; do pub publish \| tail -c 60 & done; wait` | `200`; three lines: exactly one ends in ` 200`, the other two end in ` 409` and name `nothing_to_publish` when they print a code |
| 12 | `draft "d['version'], d['installedVersion'], d['newestVersion']"`; `curl -s $T/playbook-drafts/$D/versions "${H[@]}" \| field "[i['version'] for i in d['items']]"`; `inst; shown` | `('1.2.0', '1.2.0', '1.2.0')`; `['1.2.0', '1.1.0', '1.0.0']`; `['1.2.0']`; `['three']` |
| 13 | `code -X DELETE $T/playbooks/$P/install`; `pub versions/1.1.0/publish \| head -c 200`; `inst` | `204`; a body with `"version":"1.1.0"` and `"installed":true`, ending in ` 200`; `['1.1.0']` (publishing installs when nothing was installed) |
| 14 | `curl -s $T/openapi/v1.json \| python3 -c "import sys; t=sys.stdin.read(); print('PublishPlaybookVersion' in t, 'nothing_to_publish' in t)"` | `True True` |
| 15 | `cd /home/andres/Helios/titration/.claude/worktrees/playbook-versions-and-fixes/services/titration && PRE dotnet test --filter "FullyQualifiedName~PublishPlaybook" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | One `Passed!` line, no `Failed!`, no `No test matches` |

`PRE` in step 15 stands for this literal prefix: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. Step 15 is offline and proves what a healthy stack cannot show: an install step that fails half way, data missing a requirement of the new version (`requirements_not_met`), data that cannot be checked, and another Organization. It builds the .NET solution and starts its own throwaway containers; the orchestrator does not run it beside another validation that builds the .NET solution.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Run it also after a failed step. The published playbook stays in the catalog, not installed; its name carries this run's timestamp.

```sh
code -X DELETE $T/playbooks/$P/install
code -X POST $T/analyses/pages/delete-by-conversation -d '{"conversationIds":["'$K'","'$K'-use"]}'
```
