# Validation 01 · The report tools

Feature: `report-artifact` · Epic: `03-assistant-reports` · Ticket: `01-report-tools`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, MCP http://localhost:5960, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5960/health` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/report-artifact` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

Shell preamble for the commands below (typed once per shell):

```sh
T=http://localhost:5962; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

To call a tool of the MCP server, save this helper as `/tmp/valr3-1-mcp.py` (it opens a session, calls one tool and prints the result text and whether it is an error):

```python
import json, sys, urllib.request
url = "http://localhost:5960/mcp"
base = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "X-Organization-Id": "northgate-health", "X-User-Id": "maya", "X-User-Role": "editor"}
def post(body, extra=None):
    req = urllib.request.Request(url, json.dumps(body).encode(), {**base, **(extra or {})}, method="POST")
    with urllib.request.urlopen(req) as r:
        text = r.read().decode()
        data = [l[5:].strip() for l in text.splitlines() if l.startswith("data:")]
        return r.headers.get("Mcp-Session-Id"), json.loads(data[-1] if data else text)
sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "valr3-1", "version": "1"}}})
extra = {"Mcp-Session-Id": sid} if sid else {}
try:
    post({"jsonrpc": "2.0", "method": "notifications/initialized"}, extra)
except Exception:
    pass
_, answer = post({"jsonrpc": "2.0", "id": 2, "method": sys.argv[1], "params": json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}}, extra)
res = answer["result"]
if sys.argv[1] == "tools/list":
    print(json.dumps(res))
else:
    print(json.dumps({"isError": res.get("isError", False), "text": res["content"][0]["text"]}))
```

`M tools/list` below means `python3 /tmp/valr3-1-mcp.py tools/list`; `M <tool> '<arguments json>'` means `python3 /tmp/valr3-1-mcp.py tools/call '{"name":"<tool>","arguments":<arguments json>}'`.

## Preconditions

- Saved analysis S: `POST $T/analyses/pages` with `{"title":"VALR3-1 Saved analysis","conversationId":"valr3-1-c1","origin":{"kind":"assistant"}}` → 201, note `id` as S. `PUT $T/analyses/S/calculations/totals` with `{"language":"sql","code":"select 12 as total, 'a' as label","parameters":[],"reads":[],"change":"Added totals"}` → 200. `POST $T/analyses/S/calculations/totals/results` with `{"parameters":{}}` and repeat `GET` of that result (the route the 201/200 answer names) until its status is `ok`. `PUT $T/analyses/S/page` with `{"source":"export default function Page() { return null; }","change":"First draft"}` → 200. `PUT $T/analyses/S/library` → 201 or 200.
- Unsaved analysis U: `POST $T/analyses/pages` with `{"title":"VALR3-1 Unsaved analysis","conversationId":"valr3-1-c2","origin":{"kind":"assistant"}}` → 201, note `id` as U. `PUT $T/analyses/U/page` as above → 200. Do not save it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `M tools/list` and read the entries whose name starts `titration_` and ends in `page_report`, `report_to_library`, `report_versions` or `report_version` | Seven tools: `titration_create_page_report`, `titration_get_page_report`, `titration_write_page_report`, `titration_edit_page_report`, `titration_save_report_to_library`, `titration_list_report_versions`, `titration_start_from_report_version`; each has a non-empty `description` and a `title` starting "Titration:"; `annotations.readOnlyHint` is true for get and list and false for the other five |
| 2 | `M titration_create_page_report '{"title":"VALR3-1 Report","conversationId":"valr3-1-c1","analysisId":"<S>"}'`; note `reportId` as R | `isError` false; the text is JSON whose `line` contains "VALR3-1 Report"; `data.version` is null; `data.analysis.id` is S, `data.analysis.title` is "VALR3-1 Saved analysis", `data.analysis.version` is present and `data.analysis.dataAsOf` is present; `link.path` is `/conversations/valr3-1-c1?report=<R>` and `link.label` is "VALR3-1 Report" |
| 3 | `M titration_create_page_report '{"title":"VALR3-1 Refused","conversationId":"valr3-1-c2","analysisId":"<U>"}'`, then `curl -s "${H[@]}" $T/library` | The tool answer has `isError` true and a text that starts `analysis-not-in-library:` followed by a sentence; no item of the Library is titled "VALR3-1 Refused" |
| 4 | `M titration_get_page_report '{"reportId":"<R>"}'` | `isError` false; `data.title` "VALR3-1 Report", `data.version` null, `data.text` is "", `data.inLibrary` false, `data.analysis.id` S; `data.offers.calculations` has an entry named `totals` whose `fields` contain `total` and `label`; `data.offers.blocks` is a list (it may be empty because the page has no block). Then `M titration_save_report_to_library '{"reportId":"<R>"}'` before any write: `isError` true and a text that starts `report-not-written:` |
| 5 | `M titration_write_page_report '{"reportId":"<R>","text":"# VALR3-1 Report\n\n## Summary\n\nTotal: {{totals.total}}.\n\n## Detail\n\nLabel: {{totals.label}}.\n\n::to-write \"Recommendations\"\n","change":"Drafted the report"}'` then `M titration_get_page_report '{"reportId":"<R>"}'` | The write: `isError` false, `data.written` true, `data.version` `1.0.0` (the first write), `line` contains "VALR3-1 Report". The read: `data.version` `1.0.0` and `data.text` contains `{{totals.total}}` and `## Detail` |
| 6 | `M titration_write_page_report '{"reportId":"<R>","text":"Total: {{nothing.total}}.","change":"Tried an unknown number"}'` then `M titration_get_page_report '{"reportId":"<R>"}'` | The write has `isError` true and a text that starts `unknown-reference:` and contains `nothing.total`. The read still has version `1.0.0` and the text of step 5 |
| 7 | `M titration_edit_page_report '{"reportId":"<R>","oldText":"Label: {{totals.label}}.","newText":"The label is {{totals.label}}.","change":"Reworded the detail"}'` then read the report as in step 5 | The edit: `isError` false, `data.written` true, `data.version` `1.1.0`, `line` contains "VALR3-1 Report". The read: `data.text` contains `The label is {{totals.label}}.` and still contains `Total: {{totals.total}}.` and `::to-write` |
| 8 | `M titration_edit_page_report '{"reportId":"<R>","oldText":"this passage is not there","newText":"x","change":"Tried a missing passage"}'` then `M titration_edit_page_report '{"reportId":"<R>","oldText":"{{totals.","newText":"{{totals.","change":"Tried an ambiguous passage"}'` | Both: `isError` false, `data.written` false, `data.problems` has one entry with a non-empty `message`; reading the report still gives version `1.1.0` |
| 9 | `M titration_write_page_report '{"reportId":"<R>","text":"x","change":""}'` | `isError` false, `data.written` false, a problem message; the version is still `1.1.0` |
| 10 | `M titration_save_report_to_library '{"reportId":"<R>"}'` twice, then read the report | First: `data.saved` true and the line contains "VALR3-1 Report". Second: `data.saved` false and `data.alreadyInLibrary` true. The read: `data.inLibrary` true and `data.version` still `1.1.0` |
| 11 | `M titration_list_report_versions '{"reportId":"<R>"}'` | `data.versions` has 2 entries, newest first (`1.1.0`, `1.0.0`); `data.inLibrary` true; the line contains "VALR3-1 Report" |
| 12 | `M titration_start_from_report_version '{"reportId":"<R>","number":"1.0.0","change":"Went back to the first draft"}'` then read the report | `isError` false, `data.version` `1.2.0`, `data.madeFrom` `1.0.0`; the read has version `1.2.0` and the text of version `1.0.0` (contains `Label: {{totals.label}}.`) |
| 13 | `M titration_start_from_report_version '{"reportId":"<R>","number":"1.2.0","change":"No change"}'` and `M titration_start_from_report_version '{"reportId":"<R>","number":"9.9.9","change":"No change"}'` | First: `isError` false, `data.done` false, `data.reason` `version-is-latest`. Second: `isError` false, `data.done` false, `data.reason` `version-not-found` |
| 14 | `M titration_get_page_report '{"reportId":"<R>","version":"1.0.0"}'` and `M titration_get_page_report '{"reportId":"<R>","version":"7.0.0"}'` | First: the text of version 1.0.0 and `data.version` `1.0.0`. Second: `isError` false, `data.found` false, `data.reason` `version-not-found` |
| 15 | `M titration_list_reports '{}'` | `isError` false (the earlier tool still answers) |
| 16 | Offline: `pnpm --filter @titration/mcp test 2>&1 \| grep -E 'Passed!\|Failed!' \| tail -5` | Only `Passed!` lines, no `Failed!` |
| 17 | Offline: `pnpm --filter @titration/mcp check 2>&1 \| grep -ci ' error '` | `0` |
| 18 | Offline: `grep -c 'titration_create_page_report\|titration_get_page_report\|titration_write_page_report\|titration_edit_page_report\|titration_save_report_to_library\|titration_list_report_versions\|titration_start_from_report_version' services/mcp/README.md` | `1` or more, and `grep -o 'titration_[a-z_]*report[a-z_]*' services/mcp/README.md \| sort -u \| wc -l` prints `10` or more (seven new, three earlier) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE "${H[@]}" $T/reports/pages/R; curl -s -X DELETE "${H[@]}" $T/analyses/S; curl -s -X DELETE "${H[@]}" $T/analyses/U; rm -f /tmp/valr3-1-mcp.py
```

(R is the id noted in step 2; the report was saved in step 10, so it is removed by id.) The conversation ids `valr3-1-c1` and `valr3-1-c2` were never created in the assistant service, so nothing else is left.
