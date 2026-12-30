# Validation 01 · The page frame shows one piece of a page

Feature: `report-artifact` · Epic: `04-page-pieces` · Ticket: `01-frame-single-piece`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`. Run in `/home/andres/Helios/titration/.claude/worktrees/report-artifact` for the offline steps.

## Preconditions

Every titration request carries `-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'`; the base is `T=http://localhost:5962`.

- A real conversation: open `http://localhost:5974`, send `Reply with the single word ready.`, wait for the answer (up to 120 s), read the conversation id K from the address.
- Analysis A: `POST $T/analyses/pages` with `{"title":"VALPP1 Two blocks","conversationId":"K","origin":{"kind":"assistant"}}` → 201, note `id` as A.
- Calculation: `PUT $T/analyses/A/calculations/totals` with `{"language":"python","code":"import pandas as pd\noutput(\"result\", pd.DataFrame([{\"n\": 7}, {\"n\": 9}]))","parameters":[],"reads":[]}` → 200.
- Page version 1: `PUT $T/analyses/A/page` with source P1 and `"change":"First draft"` → 200. P1 is:
  `import { AnalysisPage, useCalculation } from "@helios/ui/page";\n\nexport default function Page() {\n  const totals = useCalculation("totals");\n  return (\n    <AnalysisPage title="VALPP1 page">\n      <p>VALPP1 alpha one {totals.rows[0]?.n}</p>\n      <p>VALPP1 beta one {totals.rows[1]?.n}</p>\n    </AnalysisPage>\n  );\n}\n`
- Page version 2: the same request with source P2, which is P1 with `alpha one` replaced by `alpha two` and `beta one` by `beta two`, and `"change":"Both texts"` → 200.
- Results kept: `POST $T/analyses/A/calculations/totals/results` with `{}` → 200; repeat `GET $T/analyses/A/calculation-results` until the result of `totals` is `ok` (up to 60 s).
- `GET $T/analyses/A` → in `differs` (version 2) two entries: note the one with `order` 1 as FA (its `fingerprint`) and the one with `order` 2 as FB.
- Save: `PUT $T/analyses/A/library` → 201.
- Report R: `POST $T/reports/pages` with `{"title":"VALPP1 Report","conversationId":"K","analysisId":"A"}` → 201, note `id` as R; `PUT $T/reports/pages/R/text` with `{"source":"# VALPP1 Report\n\nVALPP1 intro.\n\n::figure FA · title \"VALPP1 Alpha piece\"\n","change":"Add the figure"}` → 200 (FA written out).
- Reading the figure: its body is drawn inside an `iframe` whose accessible name is `VALPP1 Alpha piece`; read it through the frame (`page.frameLocator('iframe[title="VALPP1 Alpha piece"]')`), waiting up to 20 s. The outer page cannot read it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In `/home/andres/Helios/titration/.claude/worktrees/report-artifact` run `pnpm --filter @titration/web test`, then `pnpm --filter @titration/web check` | Both exit 0 |
| 2 | Open `http://localhost:5974/conversations/K?report=R` | The report opens on the right with the text "VALPP1 intro." |
| 3 | Read inside the figure's frame | The text "VALPP1 alpha two" is there with the number 7 after it |
| 4 | Read inside the figure's frame for the texts "VALPP1 beta two" and "VALPP1 page" | Neither is there |
| 5 | Read the whole report page (outside the frame) for "VALPP1 beta two" and "VALPP1 alpha one" | Neither is there |
| 6 | Evaluate in the outer page `document.querySelector('iframe[title="VALPP1 Alpha piece"]').getBoundingClientRect().height` | A number greater than 0 and smaller than 300 |
| 7 | Evaluate inside the frame `document.documentElement.scrollHeight - document.documentElement.clientHeight` | `0` (no scrollbar inside the figure) |
| 8 | Press the button "Dark theme" in the top bar, wait 2 s, read inside the frame | "VALPP1 alpha two" is still there; the frame's `document.documentElement.classList.contains('dark')` is `true`; the frame's height from step 6 is still greater than 0; the scroll difference of step 7 is still `0` |
| 9 | Press "Light theme" | The frame's `classList.contains('dark')` is `false`; the text is still there |
| 10 | Reload the page | Steps 3, 4 and 7 hold again |
| 11 | List the network requests the page made since the reload | None is a `POST` to a path ending `/calculations/totals/results` (the piece reads the kept results only) |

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
