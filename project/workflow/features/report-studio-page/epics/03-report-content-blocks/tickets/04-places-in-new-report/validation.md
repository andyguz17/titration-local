# Validation 04 · The two places for text in a new report

Feature: `report-studio-page` · Epic: `03-report-content-blocks` · Ticket: `04-places-in-new-report`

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
    <AnalysisPage title="VALRS3-4 source">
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

- A1: `A=$(curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALRS3-4 source","conversationId":"valrs3-4-src","origin":{"kind":"assistant"}}' | j 'd["id"]'); echo $A` prints an id.
- A2: `code -X PUT $T/analyses/$A/calculations/totals "${H[@]}" -d '{"language":"sql","code":"select 42 as total, '"'"'north'"'"' as site, 1 as n union all select 7, '"'"'south'"'"', 2 order by n","parameters":[],"reads":[]}'` prints `200`.
- A3: `Q=$(curl -s -X POST $T/analyses/$A/calculations/totals/results "${H[@]}" -d '{"parameters":{}}' | j 'd["id"]')`; then repeat `curl -s "$T/analyses/$A/calculation-results?ids=$Q" "${H[@]}"` every second, at most 60 times, until its `status` is `ok`.
- A4: `code -X PUT $T/analyses/$A/page "${H[@]}" -d @$W/page.json` prints `200`.
- A5: `code -X PUT $T/analyses/$A/library "${H[@]}"` prints `201`.
- R1: `R=$(curl -s -X POST $T/reports/pages "${H[@]}" -H 'X-Turn-Id: valrs3-4-create' -d '{"conversationId":"valrs3-4-conv","analysisId":"'$A'","title":"VALRS3-4 report"}' | j 'd["report"]["id"]'); echo $R` prints an id.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `show` | `['1.0.0', 'place:Opening', 'part:Summary', 'part:Key numbers', 'part:Share by service', 'part:By site', 'place:For decision']` |
| 2 | `curl -s $T/reports/pages/$R "${H[@]}" \| j '[(b["title"], b["sentence"]) for b in d["blocks"] if b["kind"]=="place"]'` | `[('Opening', 'Write an opening here, or ask the Assistant to write it'), ('For decision', 'Write what you want the committee to decide')]` |
| 3 | `curl -s $T/reports/pages/$R "${H[@]}" \| j 'len({b["id"] for b in d["blocks"]})'` | `6` |
| 4 | `curl -s -w '\n%{http_code}\n' -X POST $T/reports/pages "${H[@]}" -H 'X-Turn-Id: valrs3-4-create' -d '{"conversationId":"valrs3-4-conv","analysisId":"'$A'","title":"VALRS3-4 report"}' \| tail -1; show` | `200`; the same list as step 1 |
| 5 | `curl -s $T/reports/pages/$R/versions "${H[@]}" \| j '[i["version"] for i in d["items"]]'` | `['1.0.0']` |
| 6 | In a browser open http://localhost:5974, open the Library and open the row "VALRS3-4 report" | Under the heading "VALRS3-4 report" and the line "Prepared by Maya Okafor · …" the page shows "Write an opening here, or ask the Assistant to write it" |
| 7 | Read the rest of the page; the parts are in frames `artifact-frame.html` (through `frameLocator`) | After the sentence of step 6 come the four parts (the first frame reads "Total 42 so far.", the last one is a table with the rows "north" and "south"), then "Write what you want the committee to decide", then the line starting "Every number, chart and table comes from the analysis VALRS3-4 source, version", which is the last thing on the page |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE $T/reports/pages/$R "${H[@]}"
curl -s -o /dev/null -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valrs3-4-src"]}'
curl -s -o /dev/null -X DELETE $T/analyses/$A "${H[@]}"
rm -rf $W
```
