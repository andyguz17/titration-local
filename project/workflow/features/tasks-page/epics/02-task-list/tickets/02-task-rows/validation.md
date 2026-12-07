# Validation 02 · A task's row

Feature: `tasks-page` · Epic: `02-task-list` · Ticket: `02-task-rows`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, catalog http://localhost:6206.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

- Run every command in one shell after: `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'; J='Content-Type: application/json'`.
- `A=$($TS new "VAL0202 dated" 2026-12-01); B=$($TS new "VAL0202 undated"); C=$($TS new "VAL0202 started"); $TS status $C in-progress; D=$($TS new "VAL0202 finished"); $TS status $D done`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/tasks` and type "VAL0202" in the search | Two rows under Open: "VAL0202 dated" and "VAL0202 undated" |
| 2 | Read the row "VAL0202 dated" | Under the title: "Maya Okafor · due 2026-12-01"; at the right a tag "Open" |
| 3 | Read the row "VAL0202 undated" | Under the title: "Maya Okafor · no due date"; a tag "Open" |
| 4 | Read the whole text of both rows | Neither contains "Created by hand", "by hand" or "From" |
| 5 | Click In progress in the filter | One row, "VAL0202 started", with the tag "In progress" |
| 6 | Click Done in the filter | The row "VAL0202 finished" with the tag "Done" |
| 7 | Click the row "VAL0202 finished" | The row is marked as selected and the task shows on the right |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0202
```
