# Validation 04 · Deleting a conversation deletes its analyses

Feature: `analysis-artifact` · Epic: `05-panel` · Ticket: `04-delete-with-conversation`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- Test data: `bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/make.sh e05t04a` prints `CID=… A1=… V1=…` (a conversation, a page analysis in it with the calculations `totals`, `echo` and `boom`, and the page of `/home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/page.jsx`). Note the three values. as `CIDA`, `AA`; again with `e05t04b` as `CIDB`, `AB`; again with `e05t04c` as `CIDC`, `AC`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w '%{http_code}' -X POST $A/conversations/delete "${H[@]}" -d '{"ids":["CIDA","CIDB"]}'` | Prints `204` |
| 2 | `for a in AA AB AC; do curl -s -o /dev/null -w '%{http_code} ' $T/analyses/$a "${H[@]}"; done` | Prints `404 404 200` |
| 3 | `curl -s -o /dev/null -w '%{http_code}' $A/conversations/CIDC "${H[@]}"` | Prints `200` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/analysis-artifact/fixtures/clean.sh CIDC AC
```
