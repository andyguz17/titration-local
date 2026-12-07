# Validation 03 · The search and the date filter

Feature: `conversations-page` · Epic: `02-page` · Ticket: `03-search-and-date`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: GET http://localhost:5574 answers 200 and GET http://localhost:3400/health answers 200.

Step 1 needs no server; run it in /home/andres/Helios/titration/.claude/worktrees/conversations-page. No watch mode.

## Preconditions

- The browser window is 1440 px wide. Other validations add and remove conversations on this stack at the same time: every expectation below is about the list narrowed to this validation's texts, never about the whole list. After typing, wait for the expected result up to 10 s.
- Two conversations of this validation exist: "e2t3 Alpha ward rounds" without a question, and "e2t3 Beta lab delays" whose first question is "e2t3zebra reply with the single word ok". Create them with the command below. It sends one real question to the Assistant and waits until its stream ends (up to 180 s); the question is recorded whether the Assistant answers or fails. The command prints `ready`.

```sh
python3 -c '
import json, urllib.request
A = "http://localhost:3400"
H = {"X-Organization-Id": "northgate-health", "X-User-Id": "maya", "X-User-Role": "editor", "Content-Type": "application/json"}
def call(method, path, body=None, read=True):
    r = urllib.request.Request(A + path, None if body is None else json.dumps(body).encode(), H, method=method)
    with urllib.request.urlopen(r, timeout=180) as s:
        data = s.read()
    return json.loads(data) if read else None
def new(title):
    c = call("POST", "/conversations", {"origin": {"path": "/tasks", "label": "Tasks"}})
    call("PATCH", "/conversations/" + c["id"], {"title": title})
    return c["id"]
new("e2t3 Alpha ward rounds")
beta = new("e2t3 Beta lab delays")
try:
    call("POST", "/conversations/" + beta + "/turns", {"text": "e2t3zebra reply with the single word ok", "context": {"page": {"path": "/tasks", "label": "Tasks", "kind": "tasks"}}}, read=False)
except Exception as e:
    print("turn ended with", e)
found = call("GET", "/conversations?q=e2t3zebra")
assert found["total"] == 1 and found["conversations"][0]["title"] == "e2t3 Beta lab delays", found
assert call("GET", "/conversations?q=e2t3")["total"] == 2
print("ready")
'
```

If the command does not print `ready`, the validation fails at the preconditions.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `pnpm --filter @titration/web test src/pages/conversations/ConversationsFilters.test.tsx` | Exit code 0; the output names `ConversationsFilters.test.tsx`, at least 6 tests passed, 0 failed |
| 2 | Open http://localhost:5574/conversations and type `e2t3` in the search box named "Search conversations" | Exactly two rows: "e2t3 Beta lab delays" first, "e2t3 Alpha ward rounds" second; the number on "All" is 2 |
| 3 | Read the requests to an address that contains `/api/assistant/conversations` | The last one carries `q=e2t3` and neither `updatedFrom` nor `updatedTo` |
| 4 | Replace the search text with `E2T3 ALPHA` | Exactly one row, "e2t3 Alpha ward rounds"; "All" shows 1 |
| 5 | Replace the search text with `e2t3zebra` | Exactly one row: the name "e2t3 Beta lab delays" with "e2t3zebra reply with the single word ok" under it; "All" shows 1 |
| 6 | Replace the search text with `e2t3-nothing-matches` | No table rows; the heading "No conversation matches this search or date"; the sentence "Nothing has “e2t3-nothing-matches” in its name or its first question."; a button "Clear search and date"; "All" shows 0; the heading "Conversations" and the search box with `e2t3-nothing-matches` are still there |
| 7 | Click "Clear search and date" | The search box is empty; the date control reads "Any time"; the table shows at least two rows |
| 8 | Type `e2t3` in the search box, then click the date control that reads "Any time" | A menu with the accessible name "Last message" opens with exactly five items of role `menuitemradio`, in order "Any time", "Today", "Last 7 days", "Last 30 days", "Older than 30 days"; "Any time" has `aria-checked="true"`, the other four `aria-checked="false"` |
| 9 | Click "Today" | The menu closes; the control reads "Today"; exactly the two rows of step 2; "All" shows 2 |
| 10 | Read the last request to `/api/assistant/conversations` | It carries `q=e2t3` and `updatedFrom` equal to midnight of today in the local time zone (as an ISO 8601 instant), and no `updatedTo` |
| 11 | Click the date control | The menu shows "Today" with `aria-checked="true"` and "Any time" with `aria-checked="false"` |
| 12 | Click "Last 7 days" | The control reads "Last 7 days"; two rows; "All" shows 2 |
| 13 | Click the date control, then "Last 30 days" | The control reads "Last 30 days"; two rows; "All" shows 2 |
| 14 | Click the date control, then "Older than 30 days" | The control reads "Older than 30 days"; no table rows; the heading "No conversation matches this search or date"; the sentence "Nothing with “e2t3” in its name or its first question had a message more than 30 days ago."; "All" shows 0 |
| 15 | Read the last request to `/api/assistant/conversations` | It carries `q=e2t3` and `updatedTo`, and no `updatedFrom`; `updatedTo` is between 30 days minus 5 minutes and 30 days plus 5 minutes before now |
| 16 | Click "Clear search and date" | The search box is empty; the date control reads "Any time"; the table shows at least two rows |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
python3 -c '
import json, urllib.request
H = {"X-Organization-Id": "northgate-health", "X-User-Id": "maya", "X-User-Role": "editor", "Content-Type": "application/json"}
r = urllib.request.Request("http://localhost:3400/conversations?q=e2t3&limit=200", headers=H)
ids = [c["id"] for c in json.load(urllib.request.urlopen(r))["conversations"]]
if ids:
    urllib.request.urlopen(urllib.request.Request("http://localhost:3400/conversations/delete", json.dumps({"ids": ids}).encode(), H, method="POST"))
print(len(ids), "deleted")
'
```
