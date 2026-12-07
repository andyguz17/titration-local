# Validation 01 · The head of the Tasks page

Feature: `tasks-page` · Epic: `02-task-list` · Ticket: `01-page-head`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, catalog http://localhost:6206.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

- Run every command in one shell after: `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'; J='Content-Type: application/json'`.
- `A=$($TS new "VAL0201 head task")`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/tasks` | The heading "Tasks" and, under it, the exact text "What people were asked to follow up. A task is created where the finding is: in a report, in an analysis or in the conversation." |
| 2 | Search the page text for "Mine", "Team" and "to do for you" | None of the three is on the page |
| 3 | Read the buttons of the head | "Ask" and "New task" |
| 4 | Read the filter above the list | Three items in this order: Open, In progress, Done, each followed by a number; Open is selected and its number is 1 or more |
| 5 | Click "New task" in the head | A form to create a task shows on the right, with a field for the task's text |
| 6 | Type "VAL0201" in the search | The list shows the row "VAL0201 head task" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0201
```
