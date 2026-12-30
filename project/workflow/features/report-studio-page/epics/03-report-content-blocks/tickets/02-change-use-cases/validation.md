# Validation 02 · Move, take out and write text as use cases

Feature: `report-studio-page` · Epic: `03-report-content-blocks` · Ticket: `02-change-use-cases`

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
last(){ curl -s $T/reports/pages/$R/versions "${H[@]}" | j '(d["items"][0]["version"], d["items"][0]["change"], d["items"][0]["madeWith"])'; }
code(){ curl -s -o /dev/null -w '%{http_code}\n' "$@"; }
cat > $W/page.tsx <<'PAGE'
import { AnalysisPage, DataTable, Part, Sentence, Stat, StatRow, useCalculation } from "@helios/ui/page";
export default function Page() {
  const totals = useCalculation("totals");
  return (
    <AnalysisPage title="VALRS3-2 source">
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

- A1: `A=$(curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALRS3-2 source","conversationId":"valrs3-2-src","origin":{"kind":"assistant"}}' | j 'd["id"]'); echo $A` prints an id.
- A2: `code -X PUT $T/analyses/$A/calculations/totals "${H[@]}" -d '{"language":"sql","code":"select 42 as total, '"'"'north'"'"' as site, 1 as n union all select 7, '"'"'south'"'"', 2 order by n","parameters":[],"reads":[]}'` prints `200`.
- A3: `Q=$(curl -s -X POST $T/analyses/$A/calculations/totals/results "${H[@]}" -d '{"parameters":{}}' | j 'd["id"]')`; then repeat `curl -s "$T/analyses/$A/calculation-results?ids=$Q" "${H[@]}"` every second, at most 60 times, until its `status` is `ok`.
- A4: `code -X PUT $T/analyses/$A/page "${H[@]}" -d @$W/page.json` prints `200`.
- A5: `code -X PUT $T/analyses/$A/library "${H[@]}"` prints `201`.
- R1: `R=$(curl -s -X POST $T/reports/pages "${H[@]}" -H 'X-Turn-Id: valrs3-2-create' -d '{"conversationId":"valrs3-2-conv","analysisId":"'$A'","title":"VALRS3-2 report"}' | j 'd["report"]["id"]'); echo $R` prints an id.

- V0: `AV=$(curl -s $T/analyses/$A "${H[@]}" | j 'd["version"]'); echo $AV` prints a number; `show` prints `['1.0.0', 'place:Opening', 'part:Summary', 'part:Key numbers', 'part:Share by service', 'part:By site', 'place:For decision']`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `B=$(blk 'Share by service'); code -X POST $T/reports/pages/$R/blocks/$B/move "${H[@]}" -d '{"direction":"up"}'; show; last` | `200`; `['1.1.0', 'place:Opening', 'part:Summary', 'part:Share by service', 'part:Key numbers', 'part:By site', 'place:For decision']`; `('1.1.0', {'action': 'moved', 'title': 'Share by service'}, 'person')` |
| 2 | `code -X POST $T/reports/pages/$R/blocks/$B/move "${H[@]}" -d '{"direction":"down"}'; show; last` | `200`; `['1.2.0', 'place:Opening', 'part:Summary', 'part:Key numbers', 'part:Share by service', 'part:By site', 'place:For decision']`; `('1.2.0', {'action': 'moved', 'title': 'Share by service'}, 'person')` |
| 3 | `O=$(blk Opening); D=$(blk 'For decision'); code -X POST $T/reports/pages/$R/blocks/$O/move "${H[@]}" -d '{"direction":"up"}'; code -X POST $T/reports/pages/$R/blocks/$D/move "${H[@]}" -d '{"direction":"down"}'; show` | `409`; `409` (a place for text does not move); the list still starts with `'1.2.0'` and is the one of step 2 |
| 4 | `S=$(blk 'By site'); code -X DELETE $T/reports/pages/$R/blocks/$S "${H[@]}"; show; last` | `200`; `['1.3.0', 'place:Opening', 'part:Summary', 'part:Key numbers', 'part:Share by service', 'place:For decision']`; `('1.3.0', {'action': 'removed', 'title': 'By site'}, 'person')` |
| 5 | `curl -s $T/analyses/$A "${H[@]}" \| j '(d["version"]=='$AV', "by-site" in json.dumps(d))'` | `(True, True)`: the analysis has the version it had and its page still has the part |
| 6 | `code -X DELETE $T/reports/pages/$R/blocks/$O "${H[@]}"; code -X PUT $T/reports/pages/$R/blocks/$B/text "${H[@]}" -d '{"text":"Over a part."}'; code -X DELETE $T/reports/pages/$R/blocks/no-such-block "${H[@]}"; code -X DELETE $T/reports/pages/no-such-report/blocks/$B "${H[@]}"; show` | `409`; `409`; `404`; `404`; the list still starts with `'1.3.0'` and is the one of step 4 |
| 7 | `code -X PUT $T/reports/pages/$R/blocks/$O/text "${H[@]}" -d '{"text":""}'; show` | `200`; the list still starts with `'1.3.0'` and its second entry is `'place:Opening'` |
| 8 | `code -X PUT $T/reports/pages/$R/blocks/$O/text "${H[@]}" -d '{"text":"The committee asked for this.\n\nIt meets in May."}'; last; code -X PUT $T/reports/pages/$R/blocks/$O/text "${H[@]}" -d '{"text":"The committee asked for this.\n\nIt meets in May."}'; last; curl -s $T/reports/pages/$R "${H[@]}" \| j '[(b["id"]=="'$O'", b["kind"], b["title"], b["text"], b["writtenBy"]) for b in d["blocks"]][0]'; code -X POST $T/reports/pages/$R/blocks/$O/move "${H[@]}" -d '{"direction":"up"}'` | `200`; `('1.4.0', {'action': 'edited', 'title': 'Opening'}, 'person')`; `200`; the same line again (still `'1.4.0'`); `(True, 'text', 'Opening', 'The committee asked for this.\n\nIt meets in May.', 'person')`; `409` (the first block does not move up) |
| 9 | `code -X POST $T/reports/pages/$R/blocks/$O/move "${H[@]}" -d '{"direction":"down"}'; show; last` | `200`; `['1.5.0', 'part:Summary', 'text:Opening', 'part:Key numbers', 'part:Share by service', 'place:For decision']`; `('1.5.0', {'action': 'moved', 'title': 'Opening'}, 'person')` |
| 10 | `code -X PUT $T/reports/pages/$R/blocks/$O/text "${H[@]}" -d '{"text":""}'; last; curl -s $T/reports/pages/$R "${H[@]}" \| j '[(b["kind"], b["title"], b["sentence"]) for b in d["blocks"] if b["id"]=="'$O'"]'; code -X POST $T/reports/pages/$R/blocks/$O/move "${H[@]}" -d '{"direction":"up"}'; code -X POST $T/reports/pages/$R/blocks/$O/move "${H[@]}" -d '{"direction":"down"}'` | `200`; `('1.6.0', {'action': 'edited', 'title': 'Opening'}, 'person')`; `[('place', 'Opening', 'Write an opening here, or ask the Assistant to write it')]`; `409`; `409` (a place between two parts does not move) |
| 11 | `code -X PUT $T/reports/pages/$R/blocks/$D/text "${H[@]}" -d '{"text":"Approve the proposal."}'; code -X DELETE $T/reports/pages/$R/blocks/$D "${H[@]}"; show; last` | `200`; `200`; `['1.8.0', 'part:Summary', 'place:Opening', 'part:Key numbers', 'part:Share by service', 'place:For decision']` (the place is back where the text was); `('1.8.0', {'action': 'removed', 'title': 'For decision'}, 'person')` |
| 12 | `curl -s $T/reports/pages/$R "${H[@]}" \| python3 -c 'import sys,json; b=json.load(sys.stdin)["blocks"]; b.append({"kind":"text","title":"Note","text":"A note.","writtenBy":"assistant"}); b.append({"kind":"text","title":"Second note","text":"Another note.","writtenBy":"assistant"}); print(json.dumps({"blocks":b,"change":"Added a note"}))' > $W/blocks.json; code -X PUT $T/reports/pages/$R/blocks "${H[@]}" -d @$W/blocks.json; N=$(blk Note); code -X PUT $T/reports/pages/$R/blocks/$N/text "${H[@]}" -d '{"text":""}'; last; M=$(blk 'Second note'); code -X DELETE $T/reports/pages/$R/blocks/$M "${H[@]}"; show; last` | `200`; `200`; `('1.10.0', {'action': 'removed', 'title': 'Note'}, 'person')`; `200`; `['1.11.0', 'part:Summary', 'place:Opening', 'part:Key numbers', 'part:Share by service', 'place:For decision']`; `('1.11.0', {'action': 'removed', 'title': 'Second note'}, 'person')` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE $T/reports/pages/$R "${H[@]}"
curl -s -o /dev/null -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["valrs3-2-src"]}'
curl -s -o /dev/null -X DELETE $T/analyses/$A "${H[@]}"
rm -rf $W
```
