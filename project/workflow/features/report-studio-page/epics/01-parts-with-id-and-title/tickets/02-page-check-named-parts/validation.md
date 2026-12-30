# Validation 02 · The page check refuses a part that is not named

Feature: `report-studio-page` · Epic: `01-parts-with-id-and-title` · Ticket: `02-page-check-named-parts`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5962/library` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5960/health` prints `200` (the MCP server of the same stack).

## Preconditions

Shell preamble, typed once per shell. `put_page <analysis id> <file> <change>` writes a page and prints the answer and, on the last line, the status code.

```sh
T=http://localhost:5962; D=/tmp/valrsp12; mkdir -p $D
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
put_page() { python3 -I -c 'import json,sys; print(json.dumps({"source":open(sys.argv[1]).read(),"change":sys.argv[2]}))' "$2" "$3" | curl -s -w '\n%{http_code}\n' -X PUT "$T/analyses/$1/page" "${H[@]}" -d @-; }
page() { printf '%s\n' 'import { AnalysisPage, Button, DataTable, Part, Sentence, Stat, StatRow } from "@helios/ui/page";' '' 'const rows = [{ week: "W1", total: 12 }, { week: "W2", total: 18 }];' '' 'export default function Page() {' '  return (' '    <AnalysisPage title="VALRSP12 parts" lede="Results by week.">' "$@" '    </AnalysisPage>' '  );' '}' > "$D/$PAGE"; }
```

The seven pages (each call writes one file; the lines given to `page` start at line 8 of the file):

```sh
S='      <Sentence id="opening" title="Opening sentence">Thirty results in two weeks.</Sentence>'
C1='        <h3>Results by week</h3>'
C2='        <div style={{ display: "flex", gap: 8 }}><span style={{ width: 24, height: 12, background: "var(--chart-2)" }} /><span style={{ width: 36, height: 12, background: "var(--chart-2)" }} /></div>'
C3='        <p>W1 12, W2 18</p>'
R='      <StatRow id="totals" title="Totals"><Stat label="Results" value={30} /><Stat label="Weeks" value={2} /></StatRow>'
B='      <DataTable id="week-table" title="Week table" data={rows} columns={[{ field: "week", label: "Week" }, { field: "total", label: "Total" }]} />'
PAGE=good.jsx    page "$S" "$R" '      <Part id="by-week" title="Results by week">' "$C1" "$C2" "$C3" '      </Part>' "$B"
PAGE=split.jsx   page "$S" "$C1" "$C2" "$C3"
PAGE=notitle.jsx page "$S" '      <Part id="by-week">' "$C1" '      </Part>'
PAGE=noid.jsx    page '      <Sentence title="Opening sentence">Thirty results in two weeks.</Sentence>' "$R"
PAGE=allowed.jsx page '      <style>{".valrsp12 { color: inherit; }"}</style>' "$S" '      <Stat id="results" label="Results" value={30} />' '      {rows.length > 0 ? <Sentence id="note" title="Note">Two weeks of results.</Sentence> : null}'
PAGE=bare.jsx    page "$S" '      <Stat label="Results" value={30} />' '      <Button>Refresh</Button>'
PAGE=twice.jsx   page "$S" '      <Part id="by-week" title="Results by week">' "$C1" '      </Part>' '      <Part id="by-week" title="Results again">' "$C3" '      </Part>'
```

To call a tool of the MCP server, save this helper as `/tmp/valrsp12/mcp.py` (it opens a session, calls one tool and prints the result text and whether it is an error; an argument value written `@<path>` is replaced by the content of that file):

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
sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "valrsp12", "version": "1"}}})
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

The analysis A: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALRSP12 parts","conversationId":"valrsp12-c1","origin":{"kind":"assistant"}}'` ends with `201`; note `id` as `A`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `put_page A $D/good.jsx "First page"` (A replaced by its id, here and below); then `curl -s $T/analyses/A "${H[@]}"` and note `version` as `V` | The write ends with `200`; the analysis has a `page` whose `source` contains `id="by-week"` |
| 2 | `put_page A $D/split.jsx "Chart outside a part"` | Ends with `422`; `code` is `page_rejected`; `problems` has 1 or more entries, each with `line`, `column` and a non-empty `message`; the first has `line` 9 (the heading) and every `line` is 9, 10 or 11; the first message contains `Part` |
| 3 | `put_page A $D/notitle.jsx "Part without a title"` | Ends with `422`; `code` is `page_rejected`; one problem has `line` 9 and a `message` that contains `by-week` and the word `title` |
| 4 | `put_page A $D/noid.jsx "Sentence without an id"` | Ends with `422`; `code` is `page_rejected`; one problem has `line` 8 and a `message` that contains the word `id`; no problem is on line 9 (the row has both) |
| 5 | `put_page A $D/twice.jsx "The same id twice"`; then `put_page A $D/bare.jsx "A number and a control without an id"` | Both end with `422` and `code` `page_rejected`. The first: one problem has a `message` that contains `by-week`; its `line` is 9 or 12. The second: one problem has `line` 9 and one has `line` 10, each with a `message` that contains the word `id`; no problem is on line 8 |
| 6 | `curl -s $T/analyses/A "${H[@]}"`; then `put_page A $D/allowed.jsx "Style, a number alone and an expression"`; then `put_page A $D/good.jsx "Back to the first page"` | The read: `version` is still V and `page.source` still contains `id="week-table"` (nothing refused was written). Both writes end with `200` (a `style` element, a lone `Stat` with an id and an expression that yields a named `Sentence` are allowed) |
| 7 | `python3 -I $D/mcp.py titration_write_page '{"analysisId":"A","source":"@/tmp/valrsp12/split.jsx","change":"Chart outside a part","title":"VALRSP12 parts"}'` | `isError` is false; the text is JSON with `data.written` false and `data.problems` with 1 or more entries, the first with `line` 9 and a `message` that contains `Part` |
| 8 | `python3 -I $D/mcp.py titration_write_page '{"analysisId":"A","source":"@/tmp/valrsp12/notitle.jsx","change":"Part without a title","title":"VALRSP12 parts"}'`; then `curl -s $T/analyses/A "${H[@]}"` | `isError` false; `data.written` false; a problem whose `message` contains `by-week` and `title`. The analysis still has `page.source` containing `id="week-table"` |
| 9 | `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/library "${H[@]}"`; then `curl -s -w '\n%{http_code}\n' -X POST $T/reports/pages "${H[@]}" -H 'X-Turn-Id: valrsp12-t1' -d '{"conversationId":"valrsp12-c1","analysisId":"A"}'`; note `report.id` as `R` | The first ends with `201` or `200`; the second ends with `201` and `created` is true |
| 10 | `curl -s $T/reports/pages/R "${H[@]}"` and read the entries of `blocks` whose `kind` is `part` | Exactly 4, in this order of `part`: `opening`, `totals`, `by-week`, `week-table`. The heading, the bars and the labels are the one block `by-week`, not three |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE $T/reports/pages/R "${H[@]}"
curl -s -X DELETE $T/analyses/A "${H[@]}"
curl -s -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valrsp12-c1"]}'
rm -rf /tmp/valrsp12
```
