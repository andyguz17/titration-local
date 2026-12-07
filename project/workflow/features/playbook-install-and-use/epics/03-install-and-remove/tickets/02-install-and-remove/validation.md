# Validation 02 · Install and remove a playbook

Feature: `playbook-install-and-use` · Epic: `03-install-and-remove` · Ticket: `02-install-and-remove`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented. The only source-tree files it reads are the view file names of the two sample playbooks, through the `views` helper below.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300, HFS http://localhost:5470.
```

Run alone: the orchestrator runs the validations that install a sample one at a time.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/health` prints `200` and `curl -s -o /dev/null -w '%{http_code}' -H 'X-Tenant-ID: northgate-health' 'http://localhost:5470/ViewDefinition?_summary=count'` prints `200`.

## Preconditions

- The local Organization is `northgate-health`. Titration takes it as the header `X-Organization-Id: northgate-health`; HFS takes the same Organization as the header `X-Tenant-ID: northgate-health` (`services/titration/README.md`, HFS section; `apphost/README.md`, row `hfs`).
- `PRE` stands for this literal prefix; copy it in front of the command exactly: `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.
- Inside the table a pipe is written `\|`; type it as a plain pipe.
- Paste these lines at the start of every shell command of this validation (they only define names):

```sh
T=http://localhost:5462
H=http://localhost:5470
W=/home/andres/Helios/titration/.claude/worktrees/playbook-install-and-use
LAB=example-lab-reports-by-status
MISS=example-missing-data
O=(-H "X-Organization-Id: northgate-health")
N=(-H "X-Tenant-ID: northgate-health")
views() { ls $W/services/titration/playbooks-samples/$1/views/*.json 2>/dev/null | xargs -r -n1 basename | sed 's/\.json$//'; }
field() { python3 -c "import json,sys; d=json.load(sys.stdin); print($1)"; }
item() { curl -s "$T/playbooks$2" "${O[@]}" | python3 -c "import json,sys; d=json.load(sys.stdin); d=d['items'] if isinstance(d,dict) else d; print([p['state'] for p in d if p['id']=='$1'])"; }
held() { for v in $(views $1); do echo "$v $(curl -s "${N[@]}" "$H/ViewDefinition?_id=$v&_summary=count" | python3 -c "import json,sys; print(json.load(sys.stdin)['total'])")"; done; }
```

- Steps 22 and 23 build the .NET solution and step 22 runs `dotnet test` (it starts its own throwaway containers; Docker must be running): the orchestrator does not run them beside another validation that builds the .NET solution. Each of those commands may take up to ten minutes; it has timed out only after that.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbooks/$LAB/install "${O[@]}"` | `204` (the sample is not installed from here on) |
| 2 | `item $LAB '?fresh=true'; item $MISS '?fresh=true'` | `['ready']` then `['missing']` |
| 3 | `views $LAB` | One name or more, each starting with `example_lab_reports_by_status` |
| 4 | `curl -s -o /tmp/pb-e03-install.json -w '%{http_code}\n' -X POST $T/playbooks/$LAB/install "${O[@]}"; field "d['id'], d['state'], d['installedAt']" < /tmp/pb-e03-install.json` | `200`; then `example-lab-reports-by-status`, `installed` and an instant that is not `None` and ends in `Z` |
| 5 | `curl -s $T/playbooks/$LAB "${O[@]}" \| field "d['state'], d['installedAt']"` | `installed` and the same instant as step 4 |
| 6 | `item $LAB ''` | `['installed']` |
| 7 | `held $LAB` | One line per name of step 3, each ending in ` 1` |
| 8 | `for v in $(views $LAB); do curl -s "${N[@]}" $H/ViewDefinition/$v \| field "d['id'], d['status'], [t['code'] for t in d['meta']['tag'] if t.get('system')=='http://titration.helios/tags']"; done` | One line per name of step 3: the name, `active` and `['from-playbook']` |
| 9 | `curl -s $T/analyses/views "${O[@]}" \| field "sorted(set(v['name'] for v in d['items']) & set('''$(views $LAB)'''.split()))"` | The list of every name of step 3 |
| 10 | `curl -s -w ' %{http_code}\n' -X POST $T/playbooks/$LAB/install "${O[@]}"` | Ends in ` 409`; the body has `"code":"already-installed"` |
| 11 | `item $LAB ''; held $LAB` | `['installed']`; then one line per name of step 3, each ending in ` 1` |
| 12 | `curl -s -w ' %{http_code}\n' -X POST $T/playbooks/$MISS/install "${O[@]}"` | Ends in ` 409`; the body has `"code":"requirements-not-met"` |
| 13 | `curl -s $T/playbooks/$MISS "${O[@]}" \| field "d['state'], d['installedAt']"` | `missing` and `None` |
| 14 | `held $MISS` | Every line printed ends in ` 0` (no line at all when the sample has no view file is a match) |
| 15 | `curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/playbooks/no-such-playbook/install "${O[@]}"` | `404` |
| 16 | `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbooks/no-such-playbook/install "${O[@]}"` | `404` |
| 17 | `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbooks/$LAB/install "${O[@]}"` | `204` |
| 18 | `curl -s $T/playbooks/$LAB "${O[@]}" \| field "d['state'], d['installedAt']"; item $LAB ''; held $LAB` | `ready` and `None`; then `['ready']`; then one line per name of step 3, each ending in ` 1` (Remove left the views) |
| 19 | `curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbooks/$LAB/install "${O[@]}"` | `204` |
| 20 | `curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/playbooks/$LAB/install "${O[@]}"; held $LAB; curl -s -o /dev/null -w '%{http_code}\n' -X DELETE $T/playbooks/$LAB/install "${O[@]}"; item $LAB ''` | `200` (the views already there are reused); one line per name of step 3, each ending in ` 1`; `204`; `['ready']` |
| 21 | `curl -s -o /dev/null -w '%{http_code}\n' -X POST $T/playbooks/$LAB/install` | `400` (no Organization) |
| 22 | `cd $W/services/titration && PRE dotnet test --filter "FullyQualifiedName~InstallPlaybook\|FullyQualifiedName~RemovePlaybook" 2>&1 \| grep -E 'Passed!\|Failed!\|No test matches' \| tail -5` | One `Passed!` line whose `Total:` is 12 or more, no `Failed!`, no `No test matches` (these tests cover what the stack cannot show: `requirements-unchecked`, `view-name-taken`, `views-not-made`, the views of a failed install removed and a reused one kept, the row not written, installs sent at once ending in one row, another Organization not seeing the install, the migration and its primary key, the log lines) |
| 23 | `cd $W/services/titration && PRE dotnet build -nologo -v q > /dev/null 2>&1; echo build=$?; grep -c -E '"operationId": *"(InstallPlaybook\|RemovePlaybook)"' $W/services/titration/openapi/titration.json` | `build=0`, then `2` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). The views the sample made stay in HFS: Remove never deletes them and the other validations reuse them.

```sh
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE http://localhost:5462/playbooks/example-lab-reports-by-status/install -H "X-Organization-Id: northgate-health"
rm -f /tmp/pb-e03-install.json
```
