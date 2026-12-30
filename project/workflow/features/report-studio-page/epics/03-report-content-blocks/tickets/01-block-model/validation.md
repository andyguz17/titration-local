# Validation 01 · The report's content as ordered blocks

Feature: `report-studio-page` · Epic: `03-report-content-blocks` · Ticket: `01-block-model`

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
    <AnalysisPage title="VALRS3-1 source">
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

- A1: `A=$(curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALRS3-1 source","conversationId":"valrs3-1-src","origin":{"kind":"assistant"}}' | j 'd["id"]'); echo $A` prints an id.
- A2: `code -X PUT $T/analyses/$A/calculations/totals "${H[@]}" -d '{"language":"sql","code":"select 42 as total, '"'"'north'"'"' as site, 1 as n union all select 7, '"'"'south'"'"', 2 order by n","parameters":[],"reads":[]}'` prints `200`.
- A3: `Q=$(curl -s -X POST $T/analyses/$A/calculations/totals/results "${H[@]}" -d '{"parameters":{}}' | j 'd["id"]')`; then repeat `curl -s "$T/analyses/$A/calculation-results?ids=$Q" "${H[@]}"` every second, at most 60 times, until its `status` is `ok`.
- A4: `code -X PUT $T/analyses/$A/page "${H[@]}" -d @$W/page.json` prints `200`.
- A5: `code -X PUT $T/analyses/$A/library "${H[@]}"` prints `201`.
- R1: `R=$(curl -s -X POST $T/reports/pages "${H[@]}" -H 'X-Turn-Id: valrs3-1-create' -d '{"conversationId":"valrs3-1-conv","analysisId":"'$A'","title":"VALRS3-1 report"}' | j 'd["report"]["id"]'); echo $R` prints an id.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s $T/reports/pages/$R "${H[@]}" \| j '(d["version"], [(b["kind"], b.get("part"), b["title"]) for b in d["blocks"] if b["kind"]=="part"])'` | `('1.0.0', [('part', 'summary', 'Summary'), ('part', 'key-numbers', 'Key numbers'), ('part', 'share-by-service', 'Share by service'), ('part', 'by-site', 'By site')])` |
| 2 | `curl -s $T/reports/pages/$R "${H[@]}" \| j '(len(d["blocks"]), len({b["id"] for b in d["blocks"]}), all(b["id"] and b["kind"] in ("part","text","place") for b in d["blocks"]), "source" in d, [sorted(b.keys()) for b in d["blocks"] if b["kind"]=="place"][0])'` | The two numbers are equal, then `True`, then `False` (the report has no `source`), then a list that contains `id`, `kind`, `sentence` and `title` |
| 3 | `I0=$(curl -s $T/reports/pages/$R "${H[@]}" \| j '[b["id"] for b in d["blocks"]]'); B=$(blk 'Share by service'); code -X POST $T/reports/pages/$R/blocks/$B/move "${H[@]}" -d '{"direction":"up"}'; show` | `200`; then `['1.1.0', 'place:Opening', 'part:Summary', 'part:Share by service', 'part:Key numbers', 'part:By site', 'place:For decision']` |
| 4 | `curl -s $T/reports/pages/$R/versions "${H[@]}" \| j '[(i["version"], i["change"], i["madeWith"], i["madeBy"]) for i in d["items"]]'` | `[('1.1.0', {'action': 'moved', 'title': 'Share by service'}, 'person', 'Maya Okafor'), ('1.0.0', None, …, 'Maya Okafor')]` (the third value of the second item is not checked) |
| 5 | `curl -s $T/reports/pages/$R/versions/1.0.0 "${H[@]}" \| j '([b["title"] for b in d["blocks"]], str([b["id"] for b in d["blocks"]]) == """'"$I0"'""")'` | `(['Opening', 'Summary', 'Key numbers', 'Share by service', 'By site', 'For decision'], True)` |
| 6 | `O=$(blk Opening); code -X PUT $T/reports/pages/$R/blocks/$O/text "${H[@]}" -d '{"text":"The committee asked for this."}'; curl -s $T/reports/pages/$R "${H[@]}" \| j '[(b["id"]=="'$O'", b["kind"], b["title"], b["text"], b["writtenBy"]) for b in d["blocks"]][0]'` | `200`; then `(True, 'text', 'Opening', 'The committee asked for this.', 'person')` |
| 7 | `curl -s $T/reports/pages/$R "${H[@]}" \| python3 -c 'import sys,json; b=json.load(sys.stdin)["blocks"]; b[1],b[2]=b[2],b[1]; print(json.dumps({"blocks":b,"change":"Put the chart first"}))' > $W/blocks.json; I1=$(curl -s $T/reports/pages/$R "${H[@]}" \| j 'sorted(b["id"] for b in d["blocks"])'); curl -s -w '\n%{http_code}\n' -X PUT $T/reports/pages/$R/blocks "${H[@]}" -d @$W/blocks.json \| tail -1; show; curl -s $T/reports/pages/$R/versions "${H[@]}" \| j '(d["items"][0]["change"], d["items"][0]["madeWith"])'; curl -s $T/reports/pages/$R "${H[@]}" \| j 'str(sorted(b["id"] for b in d["blocks"])) == """'"$I1"'"""' ` | `200`; `['1.3.0', 'text:Opening', 'part:Share by service', 'part:Summary', 'part:Key numbers', 'part:By site', 'place:For decision']`; `({'sentence': 'Put the chart first'}, 'assistant')`; `True` |
| 8 | `code -X PUT $T/reports/pages/$R/blocks "${H[@]}" -d '{"blocks":[{"kind":"part","part":"no-such-part","title":"Nothing"}],"change":"A part the analysis does not have"}'; code -X PUT $T/reports/pages/no-such-report/blocks "${H[@]}" -d @$W/blocks.json; code -X PUT $T/reports/pages/$R/text "${H[@]}" -d '{"source":"x"}'; show` | A status from 400 to 422 that is not 404; `404`; `404` or `405` (the whole-text write is not a route); the list still starts with `'1.3.0'` and has seven entries |
| 9 | In a browser open http://localhost:5974, open the Library and open the row "VALRS3-1 report" | The report shows the heading "VALRS3-1 report", the line "Prepared by Maya Okafor · …", the text "The committee asked for this.", and at the end the line starting "Every number, chart and table comes from the analysis VALRS3-1 source, version" |
| 10 | On the same page read the frames `artifact-frame.html` (through `frameLocator`), in page order | The frames show, in this order: "North and south by service." with a drawing under it; "Total 42 so far."; a number "42" with the label "Total"; a table with the rows "north" and "south". Before the Source line the page shows "Write what you want the committee to decide" |
| 11 | Press "Source" in the Visual \| Source switch of the report's header | The page shows the block list as text: it contains "Opening", "Summary", "Share by service", "Key numbers", "By site" and "For decision", with "Share by service" before "Summary" |
| 12 | `code -X DELETE $T/analyses/$A "${H[@]}"; curl -s $T/reports/pages/$R "${H[@]}" \| j '(d["analysis"]["deleted"], len(d["blocks"]))'` | `200`; then `(True, 6)` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE $T/reports/pages/$R "${H[@]}"
curl -s -o /dev/null -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valrs3-1-src"]}'
curl -s -o /dev/null -X DELETE $T/analyses/$A "${H[@]}"
rm -rf $W
```
