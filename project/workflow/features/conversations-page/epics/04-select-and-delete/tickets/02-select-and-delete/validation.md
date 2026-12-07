# Validation 02 · Select conversations and delete them

Feature: `conversations-page` · Epic: `04-select-and-delete` · Ticket: `02-select-and-delete`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3400/health` prints `200`.

## Preconditions

- Browser window 1440 px wide and 900 px high, menu expanded. "The foot" is the group named "For the selected conversations". Other validations create and delete conversations on this stack at the same time: only rows whose name starts with "VAL0402" are read, and counts are read only while the search box holds a text starting with "VAL0402".
- Paste these lines at the start of every shell command of this validation (the identity is the one the web sends):

```sh
A=http://localhost:3400
H=(-H "X-Organization-Id: northgate-health" -H "X-User-Id: maya" -H "X-User-Role: editor" -H "Content-Type: application/json")
mk() { ID=$(curl -s -X POST $A/conversations "${H[@]}" -d '{"origin":{"path":"/conversations","label":"Conversations"}}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])"); curl -s -o /dev/null -X PATCH $A/conversations/$ID "${H[@]}" -d "{\"title\":\"$1\"}"; echo $ID; }
titles() { curl -s -G $A/conversations --data-urlencode "q=$1" --data-urlencode "limit=200" "${H[@]}" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['total'], sorted(c['title'] for c in d['conversations']))"; }
wipe() { J=$(curl -s -G $A/conversations --data-urlencode "q=VAL0402" --data-urlencode "limit=200" "${H[@]}" | python3 -c "import json,sys; print(json.dumps({'ids':[c['id'] for c in json.load(sys.stdin)['conversations']]}))"); [ "$J" = '{"ids": []}' ] || curl -s -o /dev/null -w '%{http_code}\n' -X POST $A/conversations/delete "${H[@]}" -d "$J"; }
TS="env TASKS_BASE=http://localhost:5562 bash /home/andres/Helios/titration/.claude/workflow/features/tasks-assistant/tasks.sh"
```

- Run `wipe` once and `$TS close VAL0402` once (leftovers of an earlier run).
- Thirty rows to make the list longer than the window: `for i in $(seq -w 1 30); do mk "VAL0402 fill $i" >/dev/null; done`.
- Four rows to work on, created last: `mk "VAL0402 pick one"`, `mk "VAL0402 pick two"`, `mk "VAL0402 pick three"`, and `D=$(mk "VAL0402 pick docked")`; write down the id `$D`.
- A task that points at the last one, to open it in the Assistant dock: `$TS raw "VAL0402 task" "{\"kind\":\"assistant\",\"conversation\":\"$D\",\"page\":null}"` ends with the line `201`; `T=$($TS ids open "VAL0402 task")`; write down the id `$T`.
- `titles "VAL0402 pick"` prints `4 ['VAL0402 pick docked', 'VAL0402 pick one', 'VAL0402 pick three', 'VAL0402 pick two']` and `titles "VAL0402"` starts with `34`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5574/tasks?task=<T>` (the task id in place of `<T>`) | The task "VAL0402 task" is open; its From shows "Open the Conversation" |
| 2 | Click "Open the Conversation" | The Assistant panel (`aside[aria-label=Assistant]`) is open |
| 3 | In the page run `JSON.parse(localStorage.getItem('titration.assistant.dock.northgate-health')).state.openTabs` | The list contains the id `$D` |
| 4 | Click "See all" beside Recent in the menu | The address is http://localhost:5574/conversations and the heading "Conversations" is shown |
| 5 | Type `VAL0402 pick` in the search box (placeholder "Search by name or by what was asked") | Exactly four rows: "VAL0402 pick docked", "VAL0402 pick three", "VAL0402 pick two", "VAL0402 pick one"; the count on All is 4; the foot is not on the page |
| 6 | Inspect the list | Each of the four rows has one checkbox, named "Select VAL0402 pick docked", "Select VAL0402 pick three", "Select VAL0402 pick two" and "Select VAL0402 pick one", none checked; the head of the list (`thead`) holds no checkbox; no row holds a button with a menu (`aria-haspopup`) |
| 7 | Check "Select VAL0402 pick one" | The foot shows, in this order: "1 selected", "Deleted conversations cannot be brought back. What they saved stays in the Library.", a button "Cancel", a button "Delete" |
| 8 | Check "Select VAL0402 pick two" | The foot reads "2 selected"; the sentence and the two buttons are unchanged |
| 9 | Click "Cancel" | No checkbox is checked; the foot is not on the page; the four rows are still listed |
| 10 | Check "Select VAL0402 pick one" | The foot reads "1 selected" |
| 11 | Type ` t` at the end of the search box, so it reads `VAL0402 pick t` | Exactly two rows, "VAL0402 pick three" and "VAL0402 pick two"; no checkbox is checked; the foot is not on the page |
| 12 | Replace the search text with `VAL0402 pick` | Four rows, none checked |
| 13 | Check "Select VAL0402 pick two" | The foot reads "1 selected" |
| 14 | Open the date control "Any time" | A menu with Any time, Today, Last 7 days, Last 30 days, Older than 30 days |
| 15 | Choose "Last 7 days" | The control reads "Last 7 days"; four rows; no checkbox is checked; the foot is not on the page |
| 16 | Open the date control and choose "Any time" | The control reads "Any time"; four rows |
| 17 | Replace the search text with `VAL0402` | The count on All is 34 |
| 18 | Check "Select VAL0402 pick docked" | The foot reads "1 selected" |
| 19 | Scroll the list to its end (until a row "VAL0402 fill 01" is visible) | The foot is still visible: its `getBoundingClientRect().bottom` is at most `window.innerHeight` and its `top` is at least 0; it still reads "1 selected"; the heading "Conversations" and the search box are still visible |
| 20 | Click "Cancel" | The foot is not on the page |
| 21 | Replace the search text with `VAL0402 pick` | Four rows, none checked |
| 22 | Check "Select VAL0402 pick one" | The foot reads "1 selected" |
| 23 | Check "Select VAL0402 pick two" | The foot reads "2 selected" |
| 24 | Click "Delete" in the foot | Without a reload: exactly two rows, "VAL0402 pick docked" and "VAL0402 pick three"; the count on All is 2; the foot is not on the page |
| 25 | Run `titles "VAL0402 pick"` | `2 ['VAL0402 pick docked', 'VAL0402 pick three']` |
| 26 | Read the rows of Recent in the menu | No row reads "VAL0402 pick one" or "VAL0402 pick two" |
| 27 | Check "Select VAL0402 pick docked" | The foot reads "1 selected" |
| 28 | Click "Delete" in the foot | Exactly one row, "VAL0402 pick three"; the count on All is 1; the foot is not on the page |
| 29 | In the page run `JSON.parse(localStorage.getItem('titration.assistant.dock.northgate-health')).state.openTabs` | The list does not contain the id `$D` |
| 30 | Read the Assistant panel and Recent | Neither shows the text "VAL0402 pick docked" |
| 31 | Reload the page | The heading "Conversations" is shown |
| 32 | Type `VAL0402 pick` in the search box | Exactly one row, "VAL0402 pick three"; the count on All is 1 |
| 33 | In /home/andres/Helios/titration/.claude/worktrees/conversations-page run `pnpm --filter @titration/web test -- src/shell/ConversationsDelete.test.tsx` | Exit code 0; the output lists `ConversationsDelete.test.tsx` as passed with no failed test (it covers the failed delete with "The conversations could not be deleted. Nothing was removed." and the rows still checked, and Recent after a delete) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). With the lines of Preconditions pasted first:

```sh
wipe                  # prints 204
$TS close VAL0402     # prints closed
```
