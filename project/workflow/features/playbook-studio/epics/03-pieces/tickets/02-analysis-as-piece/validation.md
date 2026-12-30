# Validation 02 · An analysis as a piece

Feature: `playbook-studio` · Epic: `03-pieces` · Ticket: `02-analysis-as-piece`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

MCP is at http://localhost:5760. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5760/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5762; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

To list the tools of the MCP server, save this helper as `/tmp/valps32-mcp.py`:

```python
import json, urllib.request
url = "http://localhost:5760/mcp"
base = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "X-Organization-Id": "northgate-health", "X-User-Id": "maya", "X-User-Role": "editor"}
def post(body, extra=None):
    req = urllib.request.Request(url, json.dumps(body).encode(), {**base, **(extra or {})}, method="POST")
    with urllib.request.urlopen(req) as r:
        text = r.read().decode()
        data = [l[5:].strip() for l in text.splitlines() if l.startswith("data:")]
        return r.headers.get("Mcp-Session-Id"), json.loads(data[-1] if data else text)
sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "valps32", "version": "1"}}})
extra = {"Mcp-Session-Id": sid} if sid else {}
try:
    post({"jsonrpc": "2.0", "method": "notifications/initialized"}, extra)
except Exception:
    pass
_, answer = post({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}, extra)
for tool in answer["result"]["tools"]:
    if tool["name"] in ("titration_add_playbook_piece", "titration_remove_playbook_piece"):
        print(tool["name"], bool(tool.get("description")), tool.get("title"), tool.get("annotations", {}).get("readOnlyHint"))
```

How to read and wait in the browser:

- Send a message by typing it in the composer named `Message to the Assistant` and pressing Enter once. Never click the send button afterwards: while a turn runs it is Stop.
- "The turn has ended" means the composer's placeholder reads `Ask a follow-up` again. Wait for it by condition, up to 600 s; never a fixed sleep.
- The page of an analysis is drawn inside the panel's frame (`iframe`), which the outer page cannot read. Read it through the frame (`page.frameLocator('iframe')` or `page.frames()`), waiting up to 20 s. The strip, the line `Preview with …` and the notes are on the outer page.
- "Poll" means repeat the request every 2 seconds until the condition holds, for at most the time the step gives.

## Preconditions

- Conversation K and analysis A, made by asking: open `http://localhost:5774`, send `How many patients do we have, by gender? Show it as an analysis titled VALPS32 Patients.`, wait up to 120 s for the text `Being made` on the right, then up to 600 s for it to go away and for the turn to end. Read K from the address `/conversations/K`. `curl -s "${H[@]}" "$T/analyses?conversationId=K"` lists one analysis: note its `id` as A and its `title` as NAME.
- Draft D: `curl -s -X POST "${H[@]}" $T/playbook-drafts -d '{"conversationId":"K","analysisId":"A"}'` → 201; note `id` as D.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s "${H[@]}" $T/playbook-drafts/D` | 200; `status` is `draft`; `pieces` has exactly two entries: the first `{ kind: "guide", id: "guide", name: "Guide for the Assistant" }`, the second `{ kind: "analysis", id: A, name: NAME, runs: true }` |
| 2 | `python3 /tmp/valps32-mcp.py` | Two lines: `titration_add_playbook_piece True Titration: … False` and `titration_remove_playbook_piece True Titration: … False` (a title that starts `Titration:`) |
| 3 | Open `http://localhost:5774/conversations/K?playbook=D` | On the right, a group named `Pieces of the playbook` with, in this order: `Guide for the Assistant` with `Always`, NAME with `Analysis`, and the button `Add an analysis or a report`; the piece NAME has `aria-current="true"`; the line `Preview with Northgate Health data` shows; inside the frame the analysis's page shows at least one number; under the composer the line `You are making a playbook. Nothing is published until you choose Publish.` |
| 4 | Press `Add an analysis or a report`, then evaluate `document.activeElement.getAttribute('aria-label') ?? document.activeElement.getAttribute('placeholder')` | The focus is in the composer: the value is `Message to the Assistant` or the composer's placeholder `Ask a follow-up`; the address did not change |
| 5 | Press `Guide for the Assistant` in the strip, then reload | The address holds `piece=guide` before and after the reload; `Guide for the Assistant` has `aria-current="true"`; the line `Preview with Northgate Health data` is not shown |
| 6 | Press NAME in the strip | The address holds `piece=A`; the page of the analysis shows again in the frame |
| 7 | Send `Let people choose the gender at the top of the page too, and make every figure follow it.` and wait for the turn to end; then wait up to 60 s, inside the frame, for an element whose accessible name starts with `New in version` | The element exists inside the frame (the Assistant's orb on what the new version added); on the outer page and in the frame no element's whole text is exactly `New`; the strip is unchanged (two pieces and the add button) |
| 8 | Inside the frame, point at (hover) the element of step 7 and press `Seen` in the small bar that shows | The bar is named `New in version` followed by a number; after `Seen` that element is gone |
| 9 | `curl -s -X POST "${H[@]}" $T/analyses/pages -d '{"title":"VALPS32 Second","conversationId":"K","origin":{"kind":"assistant"}}'` (note `id` as B), then `curl -s -X PUT "${H[@]}" $T/analyses/B/calculations/boom -d '{"language":"sql","code":"select 1/0 as n","parameters":[],"reads":[]}'`, then `curl -s -X POST "${H[@]}" $T/analyses/B/calculations/boom/results -d '{"parameters":{}}'`; poll `curl -s "${H[@]}" $T/analyses/B/calculation-results` up to 120 s until no status is `queued` or `running`; note the final status as S. Then `curl -s "${H[@]}" $T/playbook-drafts/D` | 201, 200 and an accepted request; the draft's `pieces` now has three entries, the third `{ kind: "analysis", id: B, name: "VALPS32 Second" }` with `runs` false when S is not `ok` and true when S is `ok` |
| 10 | Reload `http://localhost:5774/conversations/K?playbook=D&piece=B` | The strip shows `VALPS32 Second` as the selected piece. When S is not `ok`: its second text reads `Analysis · does not run` and the panel shows `This analysis no longer runs` and `The data it reads has changed since the draft was made. Ask the Assistant to fix it. Publish stays off until every piece runs.` When S is `ok`: neither text shows |
| 11 | `curl -s -o /dev/null -w '%{http_code}' -X POST "${H[@]}" $T/playbook-drafts/D/pieces -d '{"kind":"analysis","id":"B"}'`, then create an analysis in another conversation: `curl -s -X POST "${H[@]}" $T/analyses/pages -d '{"title":"VALPS32 Elsewhere","conversationId":"valps32-other","origin":{"kind":"assistant"}}'` (note `id` as E) and `curl -s -X POST "${H[@]}" $T/playbook-drafts/D/pieces -d '{"kind":"analysis","id":"E"}'` | First: `200` and the draft still has three pieces. Last: 409 with `code` `not_in_conversation`; the draft still has three pieces |
| 12 | `curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D/pieces/guide/guide` | 409 with `code` `guide_always` |
| 13 | In the browser (still on K with the studio open) send `Remove the analysis VALPS32 Second from this playbook. Do not delete the analysis itself.` Poll `curl -s "${H[@]}" $T/playbook-drafts/D` up to 600 s until `pieces` has no entry with id B | `pieces` has two entries (the Guide and A). Without a reload, once the turn has ended, the strip no longer shows `VALPS32 Second` and shows NAME selected; `curl -s -o /dev/null -w '%{http_code}' "${H[@]}" $T/analyses/B` prints `200` |
| 14 | `curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D/pieces/analysis/A`, then open `http://localhost:5774/conversations/K?playbook=D` | 200 and `pieces` has one entry of kind `guide`. The strip shows `Guide for the Assistant` and `Add an analysis or a report` only; the panel reads `No pieces yet` and `Ask for an analysis in the conversation. It shows here as the first piece.`; `curl -s -o /dev/null -w '%{http_code}' "${H[@]}" $T/analyses/A` prints `200` |
| 15 | `curl -s -X POST "${H[@]}" $T/playbook-drafts/D/pieces -d '{"kind":"analysis","id":"A"}'` and reload the page | 200 with two pieces; the strip shows NAME again and its page under `Preview with Northgate Health data` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D
curl -s -X DELETE "${H[@]}" $T/analyses/B
curl -s -X DELETE "${H[@]}" $T/analyses/E
curl -s -X DELETE "${H[@]}" $T/analyses/A
rm -f /tmp/valps32-mcp.py
```

Then, in `http://localhost:5774/conversations`, select the conversation K (the one whose first message names `VALPS32 Patients`) and delete it.


## Added after the manual validation (run these too)

| # | Do | Expect |
|---|---|---|
| A1 | With the studio open on a draft that has one analysis, type `Make a second analysis titled <PREFIX> Encounters: encounters by status.` and wait until the turn ends (the button reads Send). Do not reload | The panel is still the playbook's (the strip is there, the line `You are making a playbook. Nothing is published until you choose Publish.` is under the composer); the strip holds the new analysis and it is the selected piece; the panel never reads `made by the Assistant, no playbook` |
| A2 | In the same page type `Make a report titled <PREFIX> Briefing from the first analysis.` and wait until the turn ends. Do not reload | The strip holds the report and it is the selected piece; the panel is still the playbook's |
