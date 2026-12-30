# Validation 03 · The three endpoints and the web client

Feature: `report-studio-page` · Epic: `03-report-content-blocks` · Ticket: `03-endpoints`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' -H 'X-Organization-Id: northgate-health' http://localhost:5962/library` prints `200`.

## Preconditions

Nothing is seeded: the analysis and the report are made here with requests and removed in Teardown. Run everything in one shell, in this order. A command that must end with a status prints it on its last line.

Shell preamble:

```sh
T=http://localhost:5962
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'Content-Type: application/json')
X=(-H 'X-Organization-Id: other-organization' -H 'Content-Type: application/json')
W=$(mktemp -d)
j(){ python3 -c "import sys,json; d=json.load(sys.stdin); print($1)"; }
show(){ curl -s $T/reports/pages/$R "${H[@]}" | j '[d["version"]]+[b["kind"]+":"+b["title"] for b in d["blocks"]]'; }
blk(){ curl -s $T/reports/pages/$R "${H[@]}" | j "[b['id'] for b in d['blocks'] if b['title']=='$1'][0]"; }
last(){ curl -s $T/reports/pages/$R/versions "${H[@]}" | j '(d["items"][0]["version"], d["items"][0]["change"])'; }
code(){ curl -s -o /dev/null -w '%{http_code}\n' "$@"; }
cat > $W/page.tsx <<'PAGE'
import { AnalysisPage, DataTable, Part, Sentence, Stat, StatRow, useCalculation } from "@helios/ui/page";
export default function Page() {
  const totals = useCalculation("totals");
  return (
    <AnalysisPage title="VALRS3-3 source">
      <Sentence id="summary" title="Summary" data={totals}>Total {totals.row?.total} so far.</Sentence>
      <StatRow id="key-numbers" title="Key numbers"><Stat label="Total" data={totals} field="total" /></StatRow>
      <Part id="share-by-service" title="Share by service"><figure><figcaption>North and south by service.</figcaption><svg viewBox="0 0 100 40" role="img" aria-label="Share by service"><rect x="0" y="0" width="60" height="40" /><rect x="70" y="30" width="20" height="10" /></svg></figure></Part>
      <DataTable id="by-site" title="By site" data={totals} columns={[{field:"site",label:"Site"},{field:"total",label:"Total"}]} />
    </AnalysisPage>
  );
}
PAGE
python3 -c 'import json,sys; print(json.dumps({"source":open(sys.argv[1]).read(),"change":"First draft"}))' $W/page.tsx > $W/page.json
```

Fixture (each line must give the stated result before the next):

- A1: `A=$(curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALRS3-3 source","conversationId":"valrs3-3-src","origin":{"kind":"assistant"}}' | j 'd["id"]'); echo $A` prints an id.
- A2: `code -X PUT $T/analyses/$A/calculations/totals "${H[@]}" -d '{"language":"sql","code":"select 42 as total, '"'"'north'"'"' as site, 1 as n union all select 7, '"'"'south'"'"', 2 order by n","parameters":[],"reads":[]}'` prints `200`.
- A3: `Q=$(curl -s -X POST $T/analyses/$A/calculations/totals/results "${H[@]}" -d '{"parameters":{}}' | j 'd["id"]')`; then repeat `curl -s "$T/analyses/$A/calculation-results?ids=$Q" "${H[@]}"` every second, at most 60 times, until its `status` is `ok`.
- A4: `code -X PUT $T/analyses/$A/page "${H[@]}" -d @$W/page.json` prints `200`.
- A5: `code -X PUT $T/analyses/$A/library "${H[@]}"` prints `201`.
- R1: `R=$(curl -s -X POST $T/reports/pages "${H[@]}" -H 'X-Turn-Id: valrs3-3-create' -d '{"conversationId":"valrs3-3-conv","analysisId":"'$A'","title":"VALRS3-3 report"}' | j 'd["report"]["id"]'); echo $R` prints an id.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $T/openapi/v1.json \| j '[(p, m, o.get("operationId")) for p, ms in d["paths"].items() if "/blocks/" in p and p.startswith("/reports/pages") for m, o in ms.items() if isinstance(o, dict)]'` | The list holds `('/reports/pages/{id}/blocks/{blockId}/move', 'post', 'MoveReportBlock')`, `('/reports/pages/{id}/blocks/{blockId}', 'delete', 'TakeOutReportBlock')` and `('/reports/pages/{id}/blocks/{blockId}/text', 'put', 'WriteReportBlockText')` |
| 2 | `B=$(blk 'Share by service'); curl -s -X POST $T/reports/pages/$R/blocks/$B/move "${H[@]}" -d '{"direction":"up"}' \| j '(d["id"]=="'$R'", d["version"], len(d["blocks"]))'; show` | `(True, '1.1.0', 6)`; `['1.1.0', 'place:Opening', 'part:Summary', 'part:Share by service', 'part:Key numbers', 'part:By site', 'place:For decision']` |
| 3 | `S=$(blk 'By site'); code -X DELETE $T/reports/pages/$R/blocks/$S "${H[@]}"; show` | `200`; `['1.2.0', 'place:Opening', 'part:Summary', 'part:Share by service', 'part:Key numbers', 'place:For decision']` |
| 4 | `O=$(blk Opening); code -X PUT $T/reports/pages/$R/blocks/$O/text "${H[@]}" -d '{"text":"The committee asked for this."}'; show` | `200`; `['1.3.0', 'text:Opening', 'part:Summary', 'part:Share by service', 'part:Key numbers', 'place:For decision']` |
| 5 | The `PUT` of step 4 again, then `show` | `200`; the list still starts with `'1.3.0'` |
| 6 | `code -X POST $T/reports/pages/$R/blocks/$B/move "${H[@]}" -d '{"direction":"sideways"}'; code -X POST $T/reports/pages/$R/blocks/$B/move "${H[@]}" -d '{}'; code -X PUT $T/reports/pages/$R/blocks/$O/text "${H[@]}" -d '{}'` | `400`; `400`; `400` |
| 7 | `code -X POST $T/reports/pages/$R/blocks/$O/move "${H[@]}" -d '{"direction":"up"}'; D=$(blk 'For decision'); code -X DELETE $T/reports/pages/$R/blocks/$D "${H[@]}"; code -X PUT $T/reports/pages/$R/blocks/$B/text "${H[@]}" -d '{"text":"Over a part."}'; code -X POST $T/reports/pages/$R/blocks/$D/move "${H[@]}" -d '{"direction":"up"}'` | `409`; `409`; `409`; `409` |
| 8 | `code -X POST $T/reports/pages/$R/blocks/no-such-block/move "${H[@]}" -d '{"direction":"up"}'; code -X DELETE $T/reports/pages/$R/blocks/no-such-block "${H[@]}"; code -X PUT $T/reports/pages/$R/blocks/no-such-block/text "${H[@]}" -d '{"text":"x"}'` | `404`; `404`; `404` |
| 9 | `code -X POST $T/reports/pages/no-such-report/blocks/$B/move "${H[@]}" -d '{"direction":"up"}'; code -X DELETE $T/reports/pages/no-such-report/blocks/$B "${H[@]}"; code -X PUT $T/reports/pages/no-such-report/blocks/$O/text "${H[@]}" -d '{"text":"x"}'` | `404`; `404`; `404` |
| 10 | `code -X POST $T/reports/pages/$R/blocks/$B/move "${X[@]}" -d '{"direction":"down"}'; code -X DELETE $T/reports/pages/$R/blocks/$B "${X[@]}"; code -X PUT $T/reports/pages/$R/blocks/$O/text "${X[@]}" -d '{"text":"x"}'` | `404`; `404`; `404` |
| 11 | `show; code -X DELETE $T/reports/pages/$R/blocks/$O "${H[@]}"; show` | `['1.3.0', 'text:Opening', 'part:Summary', 'part:Share by service', 'part:Key numbers', 'place:For decision']` (steps 5 to 10 made no version); `200`; `['1.4.0', 'place:Opening', 'part:Summary', 'part:Share by service', 'part:Key numbers', 'place:For decision']` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE $T/reports/pages/$R "${H[@]}"
curl -s -o /dev/null -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valrs3-3-src"]}'
curl -s -o /dev/null -X DELETE $T/analyses/$A "${H[@]}"
rm -rf $W
```
