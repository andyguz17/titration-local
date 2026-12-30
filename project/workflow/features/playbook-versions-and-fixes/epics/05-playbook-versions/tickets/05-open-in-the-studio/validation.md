# Validation 05 · Open in the studio, on Playbooks

Feature: `playbook-versions-and-fixes` · Epic: `05-playbook-versions` · Ticket: `05-open-in-the-studio`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600, mcp http://localhost:5760.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3600/health` prints `200`.

## Preconditions

- No model is used. One shell session and one browser tab. Inside the table a pipe is written `\|`; type it as a plain pipe.
- Make a real Conversation, then the publishable draft of `/home/andres/Helios/titration/.claude/workflow/features/playbook-versions-and-fixes/epics/05-playbook-versions/tickets/01-versions-stored/validation.md` (the code block under Preconditions) inside it: type the three lines below, then that block from its second line on. Its last line prints `True`.

```sh
T=http://localhost:5762; TS=$(date +%s); N="Validation 05-05 $TS"
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
K=$(curl -s -X POST http://localhost:3600/conversations "${H[@]}" -d '{"origin":{"path":"/","label":"Start"}}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")
```

- Then publish it and keep its ids: `curl -s -X POST $T/playbook-drafts/$D/publish "${H[@]}" | field "d['version'], d['installed']"` prints `('1.0.0', True)`; `P=$(draft "d['playbookId']"); echo "$P | $D | $K | $N"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $T/playbooks/$P "${H[@]}" \| field "d['conversationId'] == '$K', d['draftId'] == '$D'"` | `(True, True)` |
| 2 | Open `http://localhost:5774/playbooks/P` (P of the preamble) and wait until the detail's title is N | In the detail's head, in this order: "Installed", a button "Open in the studio", a button "Remove" |
| 3 | Press "Open in the studio" | The address becomes `http://localhost:5774/conversations/K?playbook=D` (K and D of the preamble). The region named "Playbook" shows N, the tabs Page, Try it, About, Source, and the group named "Version" reads "People get this version" and "Version 1.0.0" |
| 4 | Press the browser's back | The address is `/playbooks/P` again and the detail shows N |
| 5 | Press "Remove" and wait until a button "Install" shows | The head shows "Install" and "Open in the studio"; the row N in the list is not tagged "Installed" |
| 6 | Press "Open in the studio" | The address becomes `/conversations/K?playbook=D` and the panel shows N |
| 7 | Open `http://localhost:5774/playbooks/lab-reports-by-status` and wait until the detail's title shows | No button "Open in the studio" anywhere on the page |
| 8 | `cd /home/andres/Helios/titration/.claude/worktrees/playbook-versions-and-fixes && PRE pnpm --filter @titration/web exec vitest run -t "offers Open in the studio only for a playbook made here" --reporter=verbose 2>&1 \| tail -12` | Exit code 0; the test is listed as passed |

`PRE` stands for this literal prefix: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`. Step 8 is offline.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up; the orchestrator stops it). Run it also after a failed step. The published playbook stays in the catalog, not installed (step 5 removed its install; the first line covers a run that stopped earlier); its name carries this run's timestamp.

```sh
code -X DELETE $T/playbooks/$P/install
code -X POST $T/analyses/pages/delete-by-conversation -d '{"conversationIds":["'$K'"]}'
```

Then, in `http://localhost:5774/conversations`, select the Conversation K and delete it.
