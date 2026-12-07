# Validation 02 · The "Create a task" row

Feature: `tasks-page` · Epic: `05-ask-bar` · Ticket: `02-create-task-row`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

Run in one shell:

```sh
TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'
AID=$(curl -s -X POST $T/analyses -H "$O" -H 'Content-Type: application/json' -H "Idempotency-Key: $(uuidgen)" -d '{"name":"VAL0502 Numbat stays","periodStart":"2026-07-01","periodEnd":"2026-09-30"}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])")
read O0 P0 D0 T0 M0 <<< "$($TS counts)"; echo $AID $T0
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/reports`, press Ctrl K, type `task:` | No heading "Create a task" |
| 2 | Continue typing so the text is `task: vAL0502 check the Q3 number` | The heading "Create a task"; a row titled "VAL0502 check the Q3 number" with "about Reports, the page that is open"; a row "Open it in Tasks first, to change it"; a row "Do it with the assistant" that is disabled |
| 3 | Click the row "Do it with the assistant" | Nothing happens: the Ask bar is still open on `/reports` |
| 4 | Press Enter | The Ask bar closes; the address contains `/tasks` and `task=`; the title is "VAL0502 check the Q3 number"; For "Maya Okafor"; From "From the Ask bar · Reports"; About shows "Reports" with Open |
| 5 | In the shell: `read O1 P1 D1 T1 M1 <<< "$($TS counts)"; echo $((T1-T0))` | `1` |
| 6 | Click Open in About | The address is `http://localhost:5374/reports` |
| 7 | Open the analysis "VAL0502 Numbat stays" from `http://localhost:5374/analyses` (open its row; if it is inside a folder, open the folder first). Press Ctrl K and type `TASK:  vAL0502 review the chart` | The row "VAL0502 review the chart" with a second line containing "VAL0502 Numbat stays" and "the analysis that is open" |
| 8 | Press Tab | The Ask bar closes; the address is `/tasks/new` (with or without parameters); What to do holds "VAL0502 review the chart"; About is closed on "Analysis · VAL0502 Numbat stays" |
| 9 | In the shell: `$TS ids open "VAL0502 review" \| wc -w` | `0` |
| 10 | Click Create | The task opens with About showing "VAL0502 Numbat stays"; From "Created by hand" |
| 11 | In the shell: `$TS ids open "VAL0502" \| wc -w` | `2` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0502
curl -s -o /dev/null -X DELETE http://localhost:5362/analyses/$AID -H 'X-Organization-Id: northgate-health'
```
