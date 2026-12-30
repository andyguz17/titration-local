# Validation 03 · The Assistant in a published playbook

Feature: `playbook-versions-and-fixes` · Epic: `05-playbook-versions` · Ticket: `03-assistant-published-playbook`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600, mcp http://localhost:5760.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`, `curl -s -o /dev/null -w '%{http_code}' http://localhost:3600/health` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5760/health` prints `200`.

## Preconditions

- One shell session. Inside the table a pipe is written `\|`; type it as a plain pipe.
- Save the MCP helper of `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/epics/02-studio-and-draft/tickets/02-assistant-tools-and-context/validation.md` (the python block under Preconditions) as `/tmp/val0503-mcp.py`, unchanged.
- Make a real Conversation, then the publishable draft of `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/epics/05-playbook-versions/tickets/01-versions-stored/validation.md` (the code block under Preconditions) inside it: type the three lines below, then that block from its second line on. Its last line prints `True`.

```sh
T=http://localhost:5762; TS=$(date +%s); N="Validation 05-03 $TS"
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
K=$(curl -s -X POST http://localhost:3600/conversations "${H[@]}" -d '{"origin":{"path":"/","label":"Start"}}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")
```

- Then add:

```sh
M() { python3 /tmp/val0503-mcp.py tools/call '{"name":"'$1'","arguments":'"$2"'}'; }
has() { python3 -c "import sys; t=sys.stdin.read().replace(' ','').replace(chr(92),''); print([w in t for w in sys.argv[1:]])" "$@"; }
inst() { curl -s $T/playbooks/installed "${H[@]}" | field "[p['version'] for p in d['items'] if p['id']=='$P']"; }
```

- Steps 9 to 12 use the model. The Assistant decides by itself how to answer; no step checks its sentences, only product state. "The turn has ended" means the message box accepts a new message; wait for it as long as the Conversation shows the Assistant working. Send a message with Enter once. Each of steps 10 and 12 may be repeated once when its state did not come; a second miss is a fail.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 /tmp/val0503-mcp.py tools/list \| has titration_publish_playbook titration_write_playbook_what_changed` | `[True, True]` |
| 2 | `M titration_write_playbook_what_changed '{"draftId":"'$D'","text":"Too early"}' \| has '"written":false' not_published` | `[True, True]` |
| 3 | `M titration_publish_playbook '{"draftId":"'$D'"}' \| has '"published":true' '"version":"1.0.0"' '"installed":true'`; `P=$(draft "d['playbookId']"); inst` | `[True, True, True]`; `['1.0.0']` |
| 4 | `M titration_publish_playbook '{"draftId":"'$D'"}' \| has '"published":false' nothing_to_publish '"isError":false'` | `[True, True, True]` |
| 5 | `M titration_write_playbook_notes '{"draftId":"'$D'","text":"# Working notes\n\nValidation 05-03."}' \| has '"written":true'`; `M titration_write_playbook_about '{"draftId":"'$D'","purpose":"Checks playbook versions, by tool."}' \| has '"written":true'`; `draft "d['unpublishedChanges'], [c['part'] for c in d['changes']]"` | `[True]`; `[True]`; `(True, ['about', 'notes'])` |
| 6 | `M titration_write_playbook_what_changed '{"draftId":"'$D'","text":"Reworded what it is for"}' \| has '"written":true'`; `draft "d['whatChanged']"`; `M titration_get_playbook_draft '{"draftId":"'$D'"}' \| has '"versions"' '"notPublished":true' '"nextVersion":"1.1.0"'` | `[True]`; `Reworded what it is for`; `[True, True, True]` |
| 7 | `M titration_publish_playbook '{"draftId":"'$D'"}' \| has '"published":true' '"version":"1.1.0"' '"previousVersion":"1.0.0"'`; `inst`; `curl -s $T/playbook-drafts/$D/versions "${H[@]}" \| field "d['items'][0]['whatChanged']"` | `[True, True, True]`; `['1.1.0']`; `Reworded what it is for` |
| 8 | `M titration_publish_playbook '{"draftId":"'$D'","version":"9.9.9"}' \| has '"published":false' version_not_found`; `M titration_publish_playbook '{"draftId":"'$D'","version":"1.0.0"}' \| has '"published":true' '"version":"1.0.0"'`; `inst`; `draft "d['newestVersion'], d['unpublishedChanges']"` | `[True, True]`; `[True, True]`; `['1.0.0']`; `('1.1.0', False)` |
| 9 | In the browser open `http://localhost:5774/conversations/K` (K of the preamble; `echo $K`) and wait until the region named "Playbook" shows | The panel shows the playbook's name N; the selector under its header reads "People get version 1.0.0" |
| 10 | Type `Add a short second paragraph to the page of this playbook's analysis.` and press Enter; wait until the turn has ended; `draft "d['unpublishedChanges'], 'analysis' in [c['part'] for c in d['changes']], d['installedVersion']"` | `(True, True, '1.0.0')` |
| 11 | `NV=$(draft "d['nextVersion']"); echo $NV` | `1.2.0` |
| 12 | Type `Publish this playbook now.` and press Enter; wait until the turn has ended; `draft "d['version'], d['installedVersion'], d['unpublishedChanges']"`; `inst` | `('1.2.0', '1.2.0', False)`; `['1.2.0']`; the Conversation shows a line that reads "Published for Northgate Health and installed · version 1.2.0" |
| 13 | Type `Make a new analysis here that counts our laboratory reports by status.` and press Enter; wait until the turn has ended; `draft "len([p for p in d['pieces'] if p['kind']=='analysis']), [c['change'] for c in d['changes'] if c['part']=='analysis']"` | `2` or more, and a list that holds `added` |
| 14 | `cd /home/andres/Helios/titration/.claude/worktrees/playbook-versions-and-fixes && PRE pnpm --filter @titration/assistant exec vitest run -t "names the published playbook and its versions in the turn context" --reporter=verbose 2>&1 \| tail -15` | Exit code 0; the test is listed as passed |
| 15 | `grep -c 'titration_publish_playbook\|titration_write_playbook_what_changed' services/assistant/.agent/agents/assistant.md services/assistant/.agent/skills/product/playbook-studio/SKILL.md services/mcp/README.md`; `grep -c 'none to publish\|person presses Publish' services/assistant/.agent/skills/product/playbook-studio/SKILL.md` (in the same folder as step 14) | Three counts, each `1` or more; then `0` |

`PRE` in step 14 stands for this literal prefix: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. Steps 14 and 15 are offline: the turn context cannot be read from outside, and the two files are documentation.

## Pass

Every step's "Expect" matched (with at most one repeat of step 10 and of step 12).

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. For steps 10, 12 and 13 give what `draft` printed on the last try.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). Run it also after a failed step. The published playbook stays in the catalog, not installed; its name carries this run's timestamp.

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbooks/$P/install "${H[@]}"
curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["'$K'"]}'
```

Then, in `http://localhost:5774/conversations`, select the Conversation K and delete it.
