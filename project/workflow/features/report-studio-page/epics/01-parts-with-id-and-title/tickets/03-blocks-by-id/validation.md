# Validation 03 · A block is known by its id

Feature: `report-studio-page` · Epic: `01-parts-with-id-and-title` · Ticket: `03-blocks-by-id`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5962/library` prints `200`, `curl -s -o /dev/null -w '%{http_code}' http://localhost:5960/health` prints `200` (the MCP server of the same stack) and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`.

## Preconditions

- The sample data is loaded (the orchestrator loads it before the validators run); steps 8 to 10 need it.

Shell preamble, typed once per shell. `put_page <analysis id> <file> <change>` writes a page and prints the answer and, on the last line, the status code. `differs <analysis id> [version]` prints the `version` and the `differs` of the analysis, or of that version of it.

```sh
T=http://localhost:5962; D=/tmp/valrsp13; mkdir -p $D
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
put_page() { python3 -I -c 'import json,sys; print(json.dumps({"source":open(sys.argv[1]).read(),"change":sys.argv[2]}))' "$2" "$3" | curl -s -w '\n%{http_code}\n' -X PUT "$T/analyses/$1/page" "${H[@]}" -d @-; }
differs() { curl -s "$T/analyses/$1${2:+/versions/$2}" "${H[@]}" | python3 -I -c 'import json,sys; d=json.load(sys.stdin); print(d.get("version", d.get("number")), json.dumps(d["differs"]))'; }
page() { printf '%s\n' 'import { AnalysisPage, DataTable, Part, Sentence, Stat, StatRow } from "@helios/ui/page";' '' 'const rows = [{ week: "W1", total: 12 }, { week: "W2", total: 18 }];' '' 'export default function Page() {' '  return (' '    <AnalysisPage title="VALRSP13 parts" lede="Results by week.">' "$@" '    </AnalysisPage>' '  );' '}' > "$D/$PAGE"; }
```

The four pages:

```sh
S='      <Sentence id="opening" title="Opening sentence">Thirty results in two weeks.</Sentence>'
R='      <StatRow id="totals" title="Totals"><Stat label="Results" value={30} /><Stat label="Weeks" value={2} /></StatRow>'
W1='      <Part id="by-week" title="Results by week"><h3>Results by week</h3><p>W1 12, W2 18</p></Part>'
W2='      <Part id="by-week" title="Results by week"><h3>Results by week</h3><p>W1 12, W2 20</p></Part>'
P='      <Part id="by-service" title="Share by service"><table><tbody><tr><td>Chemistry</td><td>20</td></tr></tbody></table></Part>'
B='      <DataTable id="week-table" title="Week table" data={rows} columns={[{ field: "week", label: "Week" }, { field: "total", label: "Total" }]} />'
PAGE=v1.jsx page "$S" "$R" "$W1" "$B"
PAGE=v2.jsx page "$S" "$R" "$W2" "$B"
PAGE=v3.jsx page "$S" "$R" "$W2" "$P" "$B"
PAGE=v4.jsx page "$S" "$P" "$R" "$W2" "$B"
```

Save this as `/tmp/valrsp13/openapi.py` (it prints, for every schema of the OpenAPI document that has a `fingerprint`, a `line` and an `order` property, whether it also has `id` and `title`):

```python
import json, sys, urllib.request
doc = json.load(urllib.request.urlopen("http://localhost:5962/openapi/v1.json"))
for name, schema in doc["components"]["schemas"].items():
    props = schema.get("properties", {})
    if {"fingerprint", "line", "order"} <= set(props):
        print(name, "id" in props, "title" in props)
```

To call a tool of the MCP server, save this helper as `/tmp/valrsp13/mcp.py` (it opens a session, calls one tool and prints the result text and whether it is an error):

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
sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "valrsp13", "version": "1"}}})
extra = {"Mcp-Session-Id": sid} if sid else {}
try:
    post({"jsonrpc": "2.0", "method": "notifications/initialized"}, extra)
except Exception:
    pass
arguments = {k: open(v[1:]).read() if isinstance(v, str) and v.startswith("@/") else v for k, v in json.loads(sys.argv[2]).items()}
_, answer = post({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": sys.argv[1], "arguments": arguments}}, extra)
res = answer["result"]
print(json.dumps({"isError": res.get("isError", False), "text": res["content"][0]["text"]}))
```

The analysis A: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALRSP13 parts","conversationId":"valrsp13-c1","origin":{"kind":"assistant"}}'` ends with `201`; note `id` as `A`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `put_page A $D/v1.jsx "First page"` (A replaced by its id, here and below); then `differs A` | The write ends with `200`; note the version printed as `V` |
| 2 | `put_page A $D/v2.jsx "Other numbers by week"`; then `differs A` | The write ends with `200`; the version is V+1; `differs` has exactly 1 entry: `id` is `by-week`, `title` is `Results by week`, `fingerprint` is 64 hexadecimal characters, `line` and `order` are numbers |
| 3 | `put_page A $D/v3.jsx "Added the share by service"`; then `differs A` | `200`; the version is V+2; `differs` has exactly 1 entry: `id` `by-service`, `title` `Share by service` |
| 4 | `put_page A $D/v4.jsx "Moved the share by service up"`; then `differs A` | `200`; the version is V+3; `differs` has no entry whose `id` is `by-service`, `by-week`, `opening` or `week-table` (a part that only moved, and the parts around it, are not listed) |
| 5 | `differs A <V+1>` (the number, as the second argument) | `differs` has exactly 1 entry, with `id` `by-week` and `title` `Results by week` |
| 6 | `python3 -I $D/openapi.py` | One line or more; every line ends `True True` |
| 7 | `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/library "${H[@]}"`; then `curl -s -w '\n%{http_code}\n' -X POST $T/reports/pages "${H[@]}" -H 'X-Turn-Id: valrsp13-t1' -d '{"conversationId":"valrsp13-c1","analysisId":"A"}'`, note `report.id` as `R`; then `python3 -I $D/mcp.py titration_get_page_report '{"reportId":"R"}'` and read `data.offers.blocks` | The create ends with `201`. In `offers.blocks`: `by-service` has `kind` `part` (not `table`, though it holds an HTML table), `by-week` `part`, `week-table` `table`, `opening` `text`, `totals` `number` |
| 8 | In the browser open `http://localhost:5974`, start a new Conversation and send `Make an analysis of laboratory reports by status with a row of numbers, one chart and one table`; wait until the answer ends and the page of the analysis is drawn beside the Conversation; note the Conversation's id from the address as `C`. Inside the iframe `artifact-frame.html` (through `frameLocator`), with one `browser_evaluate`, read the `data-part` attribute of every element that has one | 3 values or more; none is empty and none appears twice |
| 9 | Send `In the chart, change only its heading to "Reports by status, this year" and nothing else`; wait until the answer ends and the version of the analysis shown in the panel is one higher. Inside the iframe, with one `browser_evaluate`, read every element matching `[data-slot=new-mark]`: its text, and the `data-part` of every element with that attribute inside it or, when there is none inside, of the nearest one around it | 1 element or more; one of them holds the text `Reports by status, this year` and at least one of its `data-part` values is one of the values of step 8 |
| 10 | In the same reading, list the `data-part` values of step 8 that belong to no element matching `[data-slot=new-mark]` | 1 value or more (a part that did not change carries no mark) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE $T/reports/pages/R "${H[@]}"
curl -s -X DELETE $T/analyses/A "${H[@]}"
curl -s -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valrsp13-c1"]}'
curl -s -X POST http://localhost:5974/api/assistant/conversations/delete -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'Content-Type: application/json' -d '{"ids":["C"]}'
rm -rf /tmp/valrsp13
```
