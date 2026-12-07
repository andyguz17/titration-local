# Validation 03 · A task whose conversation was deleted

Feature: `conversations-page` · Epic: `04-select-and-delete` · Ticket: `03-task-origin-deleted`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3400/health` prints `200`.

## Preconditions

- Browser window 1440 px wide. "From" is the value beside the label "From" in the open task.
- Paste these lines at the start of every shell command of this validation (the identity is the one the web sends; a task made by the Assistant is a task whose origin is `assistant` with the id of its conversation):

```sh
A=http://localhost:3400
H=(-H "X-Organization-Id: northgate-health" -H "X-User-Id: maya" -H "X-User-Role: editor" -H "Content-Type: application/json")
mk() { ID=$(curl -s -X POST $A/conversations "${H[@]}" -d '{"origin":{"path":"/tasks","label":"Tasks"}}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])"); curl -s -o /dev/null -X PATCH $A/conversations/$ID "${H[@]}" -d "{\"title\":\"$1\"}"; echo $ID; }
wipe() { J=$(curl -s -G $A/conversations --data-urlencode "q=VAL0403" --data-urlencode "limit=200" "${H[@]}" | python3 -c "import json,sys; print(json.dumps({'ids':[c['id'] for c in json.load(sys.stdin)['conversations']]}))"); [ "$J" = '{"ids": []}' ] || curl -s -o /dev/null -w '%{http_code}\n' -X POST $A/conversations/delete "${H[@]}" -d "$J"; }
TS="env TASKS_BASE=http://localhost:5562 bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh"
```

- Run `wipe` once and `$TS close VAL0403` once (leftovers of an earlier run).
- Two conversations: `G=$(mk "VAL0403 gone")`, `S=$(mk "VAL0403 stays")`; write down both ids.
- Three tasks: `$TS raw "VAL0403 task gone" "{\"kind\":\"assistant\",\"conversation\":\"$G\",\"page\":null}"` and `$TS raw "VAL0403 task stays" "{\"kind\":\"assistant\",\"conversation\":\"$S\",\"page\":null}"` each end with the line `201`; `BH=$($TS new "VAL0403 by hand")`.
- `TG=$($TS ids open "VAL0403 task gone")`, `TK=$($TS ids open "VAL0403 task stays")`; write down `$TG`, `$TK` and `$BH`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574/tasks?task=<TG>` (the id in place of `<TG>`) | The task "VAL0403 task gone" is open; From shows "From the Assistant" and "Open the Conversation"; the page does not show "deleted, it can no longer be opened" |
| 2 | Run `curl -s -o /dev/null -w '%{http_code}\n' -X POST $A/conversations/delete "${H[@]}" -d "{\"ids\":[\"$G\"]}"` | `204` |
| 3 | Run `curl -s -w '\n%{http_code}\n' $A/conversations/$G "${H[@]}"` | The last line is `404` and the body contains `conversation_not_found` |
| 4 | Reload the page | The task "VAL0403 task gone" is open; From shows "From the Assistant" followed by "Conversation · deleted, it can no longer be opened"; the page shows no "Open the Conversation" |
| 5 | Open `http://localhost:5574/tasks?task=<TK>` | The task "VAL0403 task stays" is open; From shows "From the Assistant" and "Open the Conversation"; the page does not show "deleted, it can no longer be opened" |
| 6 | Open `http://localhost:5574/tasks?task=<BH>` | The task "VAL0403 by hand" is open; From shows "Created by hand"; the page shows neither "Open the Conversation" nor "deleted, it can no longer be opened" |
| 7 | In /home/andres/Helios/titration/.claude/worktrees/conversations-page run `pnpm --filter @titration/web test -- src/shell/TaskDetail.test.tsx` | Exit code 0; the output lists `TaskDetail.test.tsx` as passed with no failed test (it covers the Assistant turned off, the Assistant not available, and a conversation outside the newest 50) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). With the lines of Preconditions pasted first:

```sh
wipe                  # prints 204
$TS close VAL0403     # prints closed
```
