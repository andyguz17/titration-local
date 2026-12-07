# Validation 01 · The head of a task and its Details

Feature: `tasks-page` · Epic: `03-task-detail` · Ticket: `01-detail-head-and-details`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, catalog http://localhost:6206.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

- Run every command in one shell after: `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'; J='Content-Type: application/json'`.
- `A=$($TS new "VAL0301 dated" 2026-12-01)`
- `B=$(curl -s -X POST $T/tasks -H "$O" -H "$J" -H "Idempotency-Key: $(uuidgen)" -d '{"line":"VAL0301 with text","details":"VAL0301 the longer text","dueOn":null,"origin":{"kind":"by-hand","page":null},"reference":null}' \| python3 -c "import json,sys;print(json.load(sys.stdin)['id'])"); echo $A $B`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/tasks?task=<the first id printed>` | On the right the title "VAL0301 dated" and under it a line beginning "Created by Maya Okafor ·" followed by a time |
| 2 | Read the actions of the head | "Ask the Assistant", "Edit" and a control with Open, In progress and Done where Open is selected; nothing says "Do it with the assistant" |
| 3 | Read the section "Details" | For "Maya Okafor"; Due "2026-12-01"; Status with a tag "Open"; a line From |
| 4 | Choose In progress in the control | The tag under Status reads "In progress"; the list filter moves to or counts the task under In progress |
| 5 | Choose Done in the control | A band says "Done by Maya Okafor" with a Reopen button; the tag under Status reads "Done" |
| 6 | Click Reopen | The band goes and the tag under Status reads "Open" |
| 7 | Type "VAL0301 a note" in "Add a note" and add it | Activity shows a line with "VAL0301 a note" beginning "Maya Okafor" |
| 8 | Open `http://localhost:5374/tasks?task=<the second id printed>` | "VAL0301 the longer text" shows under the head; Due reads "No date"; the word "Details" is a heading once on the page |
| 9 | Click Edit | A form shows with the task's text and a field labelled "Due"; no field is labelled "By when" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0301
```
