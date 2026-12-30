# Validation 02 · The page of paper, the linked number, the slot and the Sources line

Feature: `report-artifact` · Epic: `04-page-pieces` · Ticket: `02-paper-number-slot`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed for steps 1 to 6. Run in /home/andres/Helios/titration/.claude/worktrees/report-artifact.
```

Steps 7 to 9 use the stack of slot 8 (the orchestrator starts it with stack.py): Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800. Ready when `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`.

## Preconditions

Steps 7 to 9 only. Titration requests carry `-H 'X-Organization-Id: northgate-health' -H 'Content-Type: application/json'`, base `T=http://localhost:5962`.

- A real conversation K: open `http://localhost:5974`, send `Reply with the single word ready.`, wait for the answer (up to 120 s), read K from the address.
- Analysis A named `VALPS2 Source`: `POST $T/analyses/pages` with `{"title":"VALPS2 Source","conversationId":"K","origin":{"kind":"assistant"}}` → 201; `PUT $T/analyses/A/calculations/totals` with `{"language":"python","code":"import pandas as pd\noutput(\"result\", pd.DataFrame([{\"n\": 7}]))","parameters":[],"reads":[]}` → 200; `PUT $T/analyses/A/page` with source `import { AnalysisPage } from "@helios/ui/page";\n\nexport default function Page() {\n  return <AnalysisPage title="VALPS2 page" />;\n}\n` and `"change":"First draft"` → 200; `POST $T/analyses/A/calculations/totals/results` with `{}` → 200 and wait until `GET $T/analyses/A/calculation-results` shows it `ok`; `PUT $T/analyses/A/library` → 201.
- Report R: `POST $T/reports/pages` with `{"title":"VALPS2 Report","conversationId":"K","analysisId":"A"}` → 201; `PUT $T/reports/pages/R/text` with `{"source":"# VALPS2 Report\n\nThe count was {{totals.n}} this quarter.\n\n::to-write \"VALPS2 points for the committee, still to be written.\"\n","change":"Text"}` → 200.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` | Exit 0 |
| 2 | `pnpm --filter @helios/ui test` | Exit 0 |
| 3 | `pnpm --filter @helios/ui build` | Exit 0 |
| 4 | `pnpm --filter @helios/ui fidelity -- --all` | Exit 0; no difference above the tolerance reported for `DocumentView`, `RichText` or `Figure`, in light and in dark |
| 5 | `grep -rln "DocumentPaper\|DocumentNumber\|DocumentToWrite\|DocumentSourcesLine" packages/ui/src` and, in the same folder of each component, `ls` the files | Each part is in a component folder under `document-view/` or `rich-text/` that holds a `*.fixture.tsx`, a `*.stories.tsx` and a `*.test.tsx` |
| 6 | `grep -n "linked number\|page of paper\|to be written\|Sources line" .agents/skills/ui/SKILL.md` | At least one row for each of the four parts in the component table |
| 7 | Open `http://localhost:5974/conversations/K?report=R` | The report opens on the right with the title "VALPS2 Report" |
| 8 | Find the number 7 in the text "The count was 7 this quarter." and read its link | It is a link; its title is exactly `From VALPS2 Source, version 1`; the number is underlined |
| 9 | Read the empty section | The text "VALPS2 points for the committee, still to be written." is shown in a dashed slot |
| 10 | Read the end of the page | A "Sources" label followed by a sentence naming `VALPS2 Source`, "version 1" and "data as of" |
| 11 | Press "Dark theme" in the top bar | The number, the slot and the Sources line stay readable (text visible against the background) |
| 12 | `DELETE $T/analyses/A` then reload the page | The number reads `source deleted` and is no longer a link; the Sources line reads "The analysis VALPS2 Source was deleted. Its numbers and its figure are no longer shown." |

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
