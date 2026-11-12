# Validation 04 · The task: head, facts, About, Details and Activity

Feature: `tasks-page` · Epic: `02-tasks-page` · Ticket: `04-task-detail`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

Run in one shell:

```sh
TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'; J='Content-Type: application/json'
A=$($TS new "VAL0204 plain task" $($TS tomorrow))
B=$(curl -s -X POST $T/tasks -H "$O" -H "$J" -H "Idempotency-Key: $(uuidgen)" -d '{"line":"VAL0204 about reports","details":"VAL0204 the longer text","dueOn":null,"origin":{"kind":"ask-bar","page":"Reports"},"reference":{"kind":"page","label":"Reports","href":"/reports","id":null,"version":null}}' | python3 -c "import json,sys;print(json.load(sys.stdin)['id'])")
C=$($TS new "VAL0204 done with version" "" '{"kind":"analysis","label":"VAL0204 Some analysis","href":"/analyses","id":null,"version":"1.2"}')
curl -s -o /dev/null -X POST $T/tasks/$A/notes -H "$O" -H "$J" -d '{"text":"VAL0204 the lab answers Thursday"}'
$TS status $A in-progress; $TS status $A done; $TS status $C done; echo $A $B $C
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/tasks` and click the row "VAL0204 about reports" | On the right: the title "VAL0204 about reports"; the status control with Open selected; an Edit button; "Do it with the assistant" disabled |
| 2 | Read the facts | For "Maya Okafor"; By when "No date"; From "From the Ask bar · Reports" |
| 3 | Read About and Details | About shows "Reports" with an Open link; Details shows "VAL0204 the longer text" |
| 4 | Read Activity | One line: "Maya Okafor created this from the Ask bar", with a time; under it a field "Add a note" and Add |
| 5 | Click Open in About | The address is `http://localhost:5374/reports` |
| 6 | Open `http://localhost:5374/tasks?task=<the first id printed by the preconditions>` | The task "VAL0204 plain task" is shown; in the list filter Done is selected; the band says "Done by Maya Okafor" with a time and has a Reopen button; no "Open that version" |
| 7 | Read the rest of that task | By when contains "tomorrow"; From "Created by hand"; About says "Not about anything in the app" and "Point it at something"; there is no Details heading |
| 8 | Read its Activity, top to bottom | Four lines in this order: "created this by hand", "added a note: “VAL0204 the lab answers Thursday”", "started on it", "marked it done", each beginning "Maya Okafor" |
| 9 | Open `http://localhost:5374/tasks?task=<the third id printed by the preconditions>` | The band says "Done by Maya Okafor", shows "1.2" and "Open that version", and has Reopen; About shows "VAL0204 Some analysis" |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0204
```
