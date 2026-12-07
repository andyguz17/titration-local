# Validation 01 · The web's client for the new list

Feature: `conversations-page` · Epic: `02-page` · Ticket: `01-web-client`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: GET http://localhost:5574 answers 200 and GET http://localhost:3400/health answers 200.

Steps 1 to 3 need no server; run them in /home/andres/Helios/titration/.claude/worktrees/conversations-page. No watch mode.

## Preconditions

- The browser window is 1440 px wide and the menu is expanded. "Disabled" means `aria-disabled="true"` or the `disabled` attribute.
- One conversation of this validation exists. Create it with:

```sh
python3 -c '
import json, urllib.request
H = {"X-Organization-Id": "northgate-health", "X-User-Id": "maya", "X-User-Role": "editor", "Content-Type": "application/json"}
def call(method, path, body):
    r = urllib.request.Request("http://localhost:3400" + path, json.dumps(body).encode(), H, method=method)
    return json.load(urllib.request.urlopen(r))
c = call("POST", "/conversations", {"origin": {"path": "/tasks", "label": "Tasks"}})
call("PATCH", "/conversations/" + c["id"], {"title": "e2t1 recent check"})
print(c["id"])
'
```

It prints the id of the conversation.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run `pnpm --filter @titration/web test src/services/assistant/listConversations.test.ts` | Exit code 0; the output names `listConversations.test.ts` and reports at least 3 tests passed, 0 failed |
| 2 | Run `pnpm --filter @titration/web test src/shell/RecentConversations.test.tsx src/stores/assistant.test.ts src/services/assistant/index.test.ts` | Exit code 0; 0 failed |
| 3 | Run `pnpm --filter @titration/web check` | Exit code 0 |
| 4 | Run `curl -s -H "X-Organization-Id: northgate-health" -H "X-User-Id: maya" "http://localhost:3400/conversations?q=e2t1&limit=200"` | A JSON object with `conversations` (one entry, `title` "e2t1 recent check", `firstQuestion` null), `total` 1 and `nextCursor` null |
| 5 | Open http://localhost:5574/tasks and read the Recent section of the menu (inside the element with `data-slot="sidebar"`) | The label "Recent", "See all", and between one and five rows, each with a non-empty text |
| 6 | Read the requests the page made to an address that contains `/api/assistant/conversations` | At least one answered 200 and its query carries `limit=200` |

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
r = urllib.request.Request("http://localhost:3400/conversations?q=e2t1&limit=200", headers=H)
ids = [c["id"] for c in json.load(urllib.request.urlopen(r))["conversations"]]
if ids:
    urllib.request.urlopen(urllib.request.Request("http://localhost:3400/conversations/delete", json.dumps({"ids": ids}).encode(), H, method="POST"))
print(len(ids), "deleted")
'
```
