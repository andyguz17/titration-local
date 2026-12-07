# Validation 01 · Home reads real tasks and the sidebar counts them

Feature: `tasks-page` · Epic: `06-home-and-sidebar` · Ticket: `01-home-reads-tasks`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

- `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'; home() { curl -s $T/home/$1 -H "$O"; }`.
- Nothing is to do: `$TS counts` prints a line beginning `0 0`. If it does not, the run cannot start: report `precondition: to-do tasks exist`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `home attention \| grep -c "Task for you"; home recent \| grep -ci "tasks\? for you"; home upcoming \| grep -ci "tasks\? due"` | `0`, `0`, `0` |
| 2 | Open `http://localhost:5374/` | No row labelled "Task for you"; no text "for you" in Pick up where you left off; the Tasks entry of the sidebar shows no number |
| 3 | In the shell: `A=$($TS new "VAL0601 call the lab" $($TS tomorrow)); B=$($TS new "VAL0601 book the room" "" '{"kind":"page","label":"Reports","href":"/reports","id":null,"version":null}'); curl -s -o /dev/null -X POST $T/tasks -H "$O" -H 'Content-Type: application/json' -H 'X-User-Id: daniel' -H "Idempotency-Key: $(uuidgen)" -d '{"line":"VAL0601 daniel","details":null,"dueOn":null,"origin":{"kind":"by-hand","page":null},"reference":null}'; C=$($TS new "VAL0601 already done"); $TS status $C done; echo $A`. Reload Home | Needs you has exactly two rows labelled "Task for you": first "VAL0601 call the lab" whose second line begins "Not about anything in the app" and ends with "tomorrow"; then "VAL0601 book the room" whose second line contains "Reports" and "no date"; each has one Open button; no row contains "VAL0601 daniel" or "VAL0601 already done"; no row contains "asked" |
| 4 | Evaluate once in the browser: the computed colour of the element holding the word "tomorrow" in the first row, and of the element holding "no date" in the second row | The two colours differ |
| 5 | Read Pick up where you left off, Coming up and the sidebar | Pick up begins with "2 tasks for you" and "1 due tomorrow"; Coming up has an entry "1 task due: VAL0601 call the lab"; the sidebar's Tasks entry shows 2 |
| 6 | Click Open on the row "VAL0601 call the lab" | The address contains `/tasks` and `task=` followed by the id printed in step 3; the title is "VAL0601 call the lab" |
| 7 | Choose Done in the task's status control, without reloading | The sidebar's Tasks entry shows 1 |
| 8 | Click Home in the sidebar | One "Task for you" row, "VAL0601 book the room"; Pick up says "1 task for you" and no "due tomorrow"; Coming up has no "task due" entry |
| 9 | In the shell: `TM=$($TS tomorrow); D=$($TS new "VAL0601 second due" $TM); E=$($TS new "VAL0601 third due" $TM); home upcoming \| grep -c "2 tasks due"` | `1` |
| 10 | `curl -s $T/openapi/v1.json \| python3 -c "import json,sys;d=json.load(sys.stdin);s=d['components']['schemas'];k=[n for n in s if 'ttention' in n];print(len(k) > 0)"` | `True` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0601
for i in $(curl -s -G http://localhost:5362/tasks --data-urlencode "q=VAL0601" -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: daniel' | python3 -c "import json,sys;print(' '.join(t['id'] for t in json.load(sys.stdin)['items']))"); do curl -s -o /dev/null -X PUT http://localhost:5362/tasks/$i/status -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: daniel' -H 'Content-Type: application/json' -d '{"status":"done"}'; done
```
