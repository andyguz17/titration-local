# Validation 04 · A report references a part by its id

Feature: `report-studio-page` · Epic: `01-parts-with-id-and-title` · Ticket: `04-report-references-by-id`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5962/library` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5960/health` prints `200` (the MCP server of the same stack).

## Preconditions

- Offline steps (7 to 9) run in `/home/andres/Helios/titration/.claude/worktrees/report-studio-page` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet`.

Shell preamble, typed once per shell. `put_page <analysis id> <file> <change>` writes a page and prints the answer and, on the last line, the status code. `parts <report id>` prints the report's version and, for each block of the report whose `kind` is `part`, its `part` and its `title`.

```sh
T=http://localhost:5962; D=/tmp/valrsp14; mkdir -p $D
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
put_page() { python3 -I -c 'import json,sys; print(json.dumps({"source":open(sys.argv[1]).read(),"change":sys.argv[2]}))' "$2" "$3" | curl -s -w '\n%{http_code}\n' -X PUT "$T/analyses/$1/page" "${H[@]}" -d @-; }
parts() { curl -s "$T/reports/pages/$1" "${H[@]}" | python3 -I -c 'import json,sys; d=json.load(sys.stdin); print(d["version"], json.dumps([[b["part"], b["title"]] for b in d["blocks"] if b["kind"] == "part"]))'; }
page() { printf '%s\n' 'import { AnalysisPage, DataTable, Part, Sentence, Stat, StatRow } from "@helios/ui/page";' '' 'const rows = [{ week: "W1", total: 12 }, { week: "W2", total: 18 }];' '' 'export default function Page() {' '  return (' '    <AnalysisPage title="VALRSP14 parts" lede="Results by week.">' "$@" '    </AnalysisPage>' '  );' '}' > "$D/$PAGE"; }
```

The two pages:

```sh
S='      <Sentence id="opening" title="Opening sentence">Thirty results in two weeks.</Sentence>'
R='      <StatRow id="totals" title="Totals"><Stat label="Results" value={30} /><Stat label="Weeks" value={2} /></StatRow>'
W1='      <Part id="by-week" title="Results by week"><h3>Results by week</h3><p>W1 12, W2 18</p></Part>'
W2='      <Part id="by-week" title="Results by week"><h3>Results by week</h3><p>W1 12, W2 20</p></Part>'
B='      <DataTable id="week-table" title="Week table" data={rows} columns={[{ field: "week", label: "Week" }, { field: "total", label: "Total" }]} />'
PAGE=v1.jsx page "$S" "$R" "$W1" "$B"
PAGE=v2.jsx page "$S" "$R" "$W2" "$B"
```

To call a tool of the MCP server, save this helper as `/tmp/valrsp14/mcp.py` (it opens a session, calls one tool and prints the result text and whether it is an error):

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
sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "valrsp14", "version": "1"}}})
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

The analysis A, saved to the Library: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALRSP14 parts","conversationId":"valrsp14-c1","origin":{"kind":"assistant"}}'` ends with `201`, note `id` as `A`; `put_page A $D/v1.jsx "First page"` ends with `200`; `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A/library "${H[@]}"` ends with `201` or `200`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w '\n%{http_code}\n' -X POST $T/reports/pages "${H[@]}" -H 'X-Turn-Id: valrsp14-t1' -d '{"conversationId":"valrsp14-c1","analysisId":"A"}'` (A replaced by its id); note `report.id` as `R` | Ends with `201`; `created` is true |
| 2 | `parts R` (R replaced by its id, here and below); note the version printed as `RV` | The list is exactly `[["opening", "Opening sentence"], ["totals", "Totals"], ["by-week", "Results by week"], ["week-table", "Week table"]]` |
| 3 | `curl -s $T/reports/pages/R "${H[@]}"` and search the whole answer for a run of 64 hexadecimal characters | None stands as the `part` of a block or as a reference to a part; every `part` is one of the four ids of step 2 |
| 4 | `put_page A $D/v2.jsx "Other numbers by week"`; then `parts R` | The write ends with `200`; the report prints the same version RV and the same list as step 2 (`by-week` is still there with its title) |
| 5 | `python3 -I $D/mcp.py titration_get_page_report '{"reportId":"R"}'` and read `data.offers` | `isError` false; the parts it lists are 4, with `id` `opening`, `totals`, `by-week`, `week-table` in that order; each has a `title` equal to the one of step 2; their `kind` is, in that order, `text`, `number`, `part`, `table` |
| 6 | In the answer of step 5, look for a fingerprint | No entry of `offers` is named by, or asks to be referenced by, a run of 64 hexadecimal characters |
| 7 | Offline: `pnpm --filter @titration/mcp test; echo "exit $?"` | The last line is `exit 0` and the summary reports no failed test (it holds the refusal of a part id the analysis does not have) |
| 8 | Offline: `pnpm --filter @titration/web test; echo "exit $?"` | The last line is `exit 0` and the summary reports no failed test (it holds the part's title as the accessible name of the figure) |
| 9 | Offline: `grep -ci -e 'fingerprint' -e '64 hexadecimal' services/assistant/.agent/skills/product/report-from-analysis/SKILL.md`; then `grep -ci -e 'title' services/assistant/.agent/skills/product/report-from-analysis/SKILL.md`; then `pnpm --filter @titration/assistant test; echo "exit $?"` | The first prints `0`; the second prints 1 or more; the last line of the third is `exit 0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE $T/reports/pages/R "${H[@]}"
curl -s -X DELETE $T/analyses/A "${H[@]}"
curl -s -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valrsp14-c1"]}'
rm -rf /tmp/valrsp14
```
