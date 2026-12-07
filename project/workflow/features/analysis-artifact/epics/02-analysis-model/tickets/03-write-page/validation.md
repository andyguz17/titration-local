# Validation 03 · Write the page

Feature: `analysis-artifact` · Epic: `02-analysis-model` · Ticket: `03-write-page`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- C1, a page analysis: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VAL e02t03","conversationId":"val-e02t03","origin":{"kind":"assistant"}}'` Note `id` as `A1`.
- P, write the page with source `<s>` (a JSON string): `curl -s -w '\n%{http_code}\n' -X PUT $T/analyses/A1/page "${H[@]}" -d '{"source":"<s>"}'`
- OK is this source: `import { AnalysisPage, Stat, StatRow, useCalculation } from \"@helios/ui/page\";\nimport { useState, useEffect } from \"react\";\nexport default function Page() {\n  const [n, setN] = useState(0);\n  useEffect(() => { setN(1); }, []);\n  const totals = useCalculation(\"totals\");\n  const big = totals.rows.filter((r) => r.n > 0).map((r) => r.n).reduce((a, b) => a + b, n);\n  return (<AnalysisPage title=\"VAL\"><StatRow><Stat label=\"Rows\" value={big} /></StatRow></AnalysisPage>);\n}\n`
- WRAP(`<x>`) is: `import { AnalysisPage } from \"@helios/ui/page\";\nexport default function Page() {\n  <x>\n  return <AnalysisPage title=\"VAL\" />;\n}\n`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | P with OK | Ends with `200`; the body has `"revision":1` and a `source` that contains `useCalculation("totals")` |
| 2 | P with OK again | Ends with `200`; the `source` is identical to the one of step 1 |
| 3 | P with `import { AnalysisPage } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VAL\"\n}\n` | Ends with `422`; has `page_rejected` and a problem with `"line":4` |
| 4 | `curl -s $T/analyses/A1 "${H[@]}"` | The page's source still contains `useCalculation("totals")` |
| 5 | P with `import _ from \"lodash\";\nexport default function Page() { return null; }\n` | Ends with `422` with `lodash is not something a page can import.` |
| 6 | P with `import { Nope } from \"@helios/ui/page\";\nexport default function Page() { return null; }\n` | Ends with `422`; a problem names `Nope` |
| 7 | P with WRAP of each, one request each: `while (false) {}` · `for (const x of []) {}` · `do {} while (false);` · `function* g() {}` | Each ends with `422` with `Loops are not written by hand in a page; use map, filter or reduce on the rows.` |
| 8 | P with WRAP of each: `const f = async () => {};` · `new Promise(() => {});` · `setInterval(() => {}, 1000);` | Each ends with `422` with `A page does not wait by itself; its data comes from useCalculation.` |
| 9 | P with `import { AnalysisPage } from \"@helios/ui/page\";\nfunction Page() { return <AnalysisPage title=\"VAL\" />; }\n` | Ends with `422` with `The page needs a default export.` |
| 10 | `curl -s $T/analyses/A1 "${H[@]}"` | `"revision":2` (only the two accepted writes counted) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE $T/analyses/A1 "${H[@]}"
```
