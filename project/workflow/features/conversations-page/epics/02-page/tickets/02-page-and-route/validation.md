# Validation 02 · The page Conversations and its route

Feature: `conversations-page` · Epic: `02-page` · Ticket: `02-page-and-route`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: GET http://localhost:5574 answers 200 and GET http://localhost:3400/health answers 200.

Step 1 needs no server; run it in /home/andres/Helios/titration/.claude/worktrees/conversations-page. No watch mode.

## Preconditions

- The browser window is 1440 px wide and the menu is expanded. "Disabled" means `aria-disabled="true"` or the `disabled` attribute. "Current entry" means a menu item (inside the element with `data-slot="sidebar"`) that carries `aria-current="page"` or `data-active="true"`. Other validations add and remove conversations on this stack at the same time: never read anything from the list before it is narrowed to the prefix `e2t2`.
- 52 conversations of this validation exist: "e2t2 page 01" to "e2t2 page 51", created in that order, and last "e2t2 With a question", whose first question is "e2t2 reply with the single word ok". Create them with the command below. It sends one real question to the Assistant and waits until its stream ends (up to 180 s); the question is recorded whether the Assistant answers or fails. The command prints `ready` and the last-message instant of "e2t2 With a question" (`updatedAt`, UTC).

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
for n in range(1, 52):
    new("e2t2 page %02d" % n)
last = new("e2t2 With a question")
try:
    call("POST", "/conversations/" + last + "/turns", {"text": "e2t2 reply with the single word ok", "context": {"page": {"path": "/tasks", "label": "Tasks", "kind": "tasks"}}}, read=False)
except Exception as e:
    print("turn ended with", e)
found = call("GET", "/conversations?q=e2t2&limit=1")
top = found["conversations"][0]
assert found["total"] == 52 and top["title"] == "e2t2 With a question" and top["firstQuestion"] == "e2t2 reply with the single word ok", found
print("ready", top["updatedAt"])
'
```

If the command does not print `ready`, the validation fails at the preconditions.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `pnpm --filter @titration/web test src/pages/conversations/lastMessage.test.ts` | Exit code 0; the output names `lastMessage.test.ts`, at least 3 tests passed, 0 failed |
| 2 | Open http://localhost:5574/tasks and inspect "See all" in the Recent section of the menu | It is a link whose `href` ends with `/conversations`; it is not disabled |
| 3 | Inspect the rows of Recent | There is at least one row and every row is disabled |
| 4 | Click "See all" | The address is http://localhost:5574/conversations; no menu entry is current |
| 5 | Read the head of the page in the main region | A heading "Conversations"; the text "Every conversation you have had with the Assistant."; a button "New conversation" that is disabled |
| 6 | Read the group labelled "Show" | Three buttons: "All" with `aria-pressed="true"` and a number after the word; "Saved something" and "Nothing saved", both disabled, their text exactly those words with no digit |
| 7 | Read the search box and the control after it | A search input with the accessible name "Search conversations" and the placeholder "Search by name or by what was asked"; a button that reads "Any time" |
| 8 | Read the column heads of the table | "Conversation", "What it saved" and "Last message" appear, in that order |
| 9 | Type `e2t2` in the search box and wait until the first row reads "e2t2 With a question" (up to 10 s) | The number on "All" is 52 |
| 10 | Read the first row | The name "e2t2 With a question" and under it "e2t2 reply with the single word ok"; the name is not inside a link; the cell under "What it saved" has no text; the cell under "Last message" reads "Today " followed by the hour and minute (24 hours, two digits each) of the instant printed by the preconditions, converted to the local time zone |
| 11 | Read the second and third rows | "e2t2 page 51", then "e2t2 page 50"; under each name there is no question; "Last message" starts with "Today " |
| 12 | Click the name "e2t2 With a question" once | The address is still http://localhost:5574/conversations and the page is the same |
| 13 | Read the requests to an address that contains `/api/assistant/conversations` whose query carries `q=e2t2` | The last one has no `cursor` and either no `limit` or `limit=50`; none carries `cursor` |
| 14 | Scroll the list to its end (scroll the nearest scrolling ancestor of the table to its bottom; repeat until the position no longer changes, up to 10 s) | A row "e2t2 page 01" is on the page |
| 15 | Read the same requests again | One request carries `q=e2t2` and a non-empty `cursor` |
| 16 | Read the whole text of the main region | The number on "All" is still 52; no text matches "first" followed by a space and a number (for example "first 50") |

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
r = urllib.request.Request("http://localhost:3400/conversations?q=e2t2&limit=200", headers=H)
ids = [c["id"] for c in json.load(urllib.request.urlopen(r))["conversations"]]
if ids:
    urllib.request.urlopen(urllib.request.Request("http://localhost:3400/conversations/delete", json.dumps({"ids": ids}).encode(), H, method="POST"))
print(len(ids), "deleted")
'
```
