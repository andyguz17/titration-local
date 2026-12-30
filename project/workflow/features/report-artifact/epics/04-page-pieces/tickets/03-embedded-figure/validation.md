# Validation 03 · The figure of a report

Feature: `report-artifact` · Epic: `04-page-pieces` · Ticket: `03-embedded-figure`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`. Steps 1 and 2 run in `/home/andres/Helios/titration/.claude/worktrees/report-artifact`.

## Preconditions

Titration requests carry `-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'`, base `T=http://localhost:5962`.

- A real conversation K: open `http://localhost:5974`, send `Reply with the single word ready.`, wait for the answer (up to 120 s), read K from the address.
- Analysis A: `POST $T/analyses/pages` with `{"title":"VALEF3 Source","conversationId":"K","origin":{"kind":"assistant"}}` → 201. `PUT $T/analyses/A/calculations/totals` with `{"language":"python","code":"import pandas as pd\noutput(\"result\", pd.DataFrame([{\"n\": 7}, {\"n\": 9}]))","parameters":[],"reads":[]}` → 200.
- Page version 1: `PUT $T/analyses/A/page` with source P1 and `"change":"First draft"` → 200. P1: `import { AnalysisPage, useCalculation } from "@helios/ui/page";\n\nexport default function Page() {\n  const totals = useCalculation("totals");\n  return (\n    <AnalysisPage title="VALEF3 page">\n      <p>VALEF3 alpha one {totals.rows[0]?.n}</p>\n      <p>VALEF3 beta one {totals.rows[1]?.n}</p>\n    </AnalysisPage>\n  );\n}\n`
- Page version 2: P2 is P1 with `alpha one` replaced by `alpha two` and `beta one` by `beta two`; `PUT $T/analyses/A/page` with P2 and `"change":"Both texts"` → 200.
- `POST $T/analyses/A/calculations/totals/results` with `{}` → 200; wait until `GET $T/analyses/A/calculation-results` shows `totals` as `ok` (up to 60 s). `GET $T/analyses/A` → `differs` holds two entries: note the `fingerprint` of the one with `order` 2 as FB (the second block). `PUT $T/analyses/A/library` → 201.
- Report R: `POST $T/reports/pages` with `{"title":"VALEF3 Report","conversationId":"K","analysisId":"A"}` → 201, note `id` as R, and note `analysis.dataAsOf` as D. `PUT $T/reports/pages/R/text` with `{"source":"# VALEF3 Report\n\nVALEF3 intro.\n\n::figure FB · title \"VALEF3 Beta piece\"\n","change":"Add the figure"}` → 200 (FB written out).
- Reading the figure: its body is inside an `iframe` named `VALEF3 Beta piece`; read it through `page.frameLocator('iframe[title="VALEF3 Beta piece"]')`, waiting up to 20 s. The caption and the line under it are in the outer page.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` then `pnpm --filter @helios/ui test` then `pnpm --filter @helios/ui fidelity -- --all` | All exit 0 |
| 2 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test` | Both exit 0 |
| 3 | Open `http://localhost:5974/conversations/K?report=R` | The report opens on the right with the text "VALEF3 intro." |
| 4 | Read inside the figure's frame | "VALEF3 beta two" is there with the number 9 after it |
| 5 | Search the frame and the whole page for "VALEF3 alpha two", "VALEF3 alpha one" and "VALEF3 page" | None is found anywhere |
| 6 | Read the text above the frame | The caption `VALEF3 Beta piece` is above the frame |
| 7 | Read the text under the frame | `From the analysis VALEF3 Source, version 2 · data as of ` followed by the date D as the page shows data dates; `VALEF3 Source` is a link |
| 8 | Evaluate inside the frame `document.documentElement.scrollHeight - document.documentElement.clientHeight`, and in the outer page the iframe's `getBoundingClientRect().height` | The difference is `0`; the height is greater than 0 and smaller than 300 |
| 9 | Press "Dark theme", wait 2 s, repeat steps 4 and 8 | The text is still there; the frame's `<html>` has the class `dark`; the difference is still `0` |
| 10 | Press "Light theme", then narrow the window to 700 px wide and repeat step 8 | The frame has no `dark` class; the difference is `0` after the resize and the iframe's height has not left 0 to 300 |
| 11 | List the network requests made since step 3 | None is a `POST` to a path ending `/calculations/totals/results` |
| 12 | Click the link `VALEF3 Source` | The analysis opens beside the same conversation: the address is `/conversations/K?analysis=A&version=2` (the report is no longer in the address) and the analysis page shows |
| 13 | `DELETE $T/analyses/A`, then open `http://localhost:5974/conversations/K?report=R` again | No iframe named `VALEF3 Beta piece` exists; the text "The analysis this figure came from was deleted." is shown; the line under it reads `From the analysis VALEF3 Source, version 2 · deleted` and `VALEF3 Source` is not a link |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/R
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/analyses/A
```

Then, in `http://localhost:5974/conversations`, select the conversation K and delete it (its unsaved report goes with it).
