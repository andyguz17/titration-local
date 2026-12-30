# Validation 03 · A report piece draws its figures

Feature: `playbook-versions-and-fixes` · Epic: `04-studio-clarity` · Ticket: `03-report-piece-figures`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

Shell preamble (typed once per shell):

```sh
T=http://localhost:5762; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

How to read in the browser:

- No step needs the Assistant: nothing is typed in the composer.
- A figure is drawn inside a frame (`iframe`) the outer page cannot read. Read it through the frame (`page.frameLocator('iframe')` or `page.frames()`), waiting up to 30 s. The title of the figure, the line under it and the slots are on the outer page.
- "Poll" means repeat the request every 2 seconds until the condition holds, for at most the time the step gives.

## Preconditions

- A new playbook: open `http://localhost:5774/playbooks`, press `New playbook` and wait up to 30 s until the address is `/conversations/K?playbook=D`. Note K and D.
- View V (the calculation reads it, so the playbook stays publishable): `V=valpf43p_$(date +%s); curl -s -o /dev/null -w '%{http_code}' -X POST "${H[@]}" $T/analyses/views -H "Idempotency-Key: $V" -d '{"definition":{"resourceType":"ViewDefinition","name":"'$V'","description":"One row per patient: the recorded gender","resource":"Patient","select":[{"column":[{"name":"patient_id","path":"id","type":"id","description":"The patient id of the row"},{"name":"gender","path":"gender","type":"code","description":"The gender of the row"}]}]}}'` → 201.
- Analysis A in K:
  1. `curl -s -X POST "${H[@]}" $T/analyses/pages -d '{"title":"VALPF43 Counts","conversationId":"K","origin":{"kind":"assistant"}}'` → 201, note `id` as A.
  2. `curl -s -X PUT "${H[@]}" $T/analyses/A/calculations/totals -d '{"language":"sql","code":"select 42 as total, 7 as second from '$V' having count(*) >= 0","parameters":[],"reads":[]}'` → 200 (one row, `total` 42 and `second` 7, whatever the view holds).
  3. `curl -s -X POST "${H[@]}" $T/analyses/A/calculations/totals/results -d '{"parameters":{}}'`; note the `id` of the answer as Q; poll `curl -s "${H[@]}" "$T/analyses/A/calculation-results?ids=$Q"` up to 120 s until its status is `ok`.
  4. `curl -s -X PUT "${H[@]}" $T/analyses/A/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALPF43 Counts\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"First draft"}'` → 200.
- Report R in K: `curl -s -X POST "${H[@]}" $T/reports/pages -d '{"title":"VALPF43 Briefing","conversationId":"K","analysisId":"A"}'` → 201, note `id` as R. Then `curl -s "${H[@]}" $T/reports/pages/R` and note `offers.blocks[0].fingerprint` as F (the list has at least one entry).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -o /dev/null -w '%{http_code}' -X PUT "${H[@]}" $T/reports/pages/R/text -d '{"source":"# VALPF43 Briefing\n\n## Summary\nThe total was {{totals.total}}.\n\n## The numbers\n::figure F · title \"VALPF43 totals figure\"\n\n## For discussion\n::to-write \"VALPF43 points for the committee.\"\n","change":"First text"}'` (with F replaced by its value) | `200` |
| 2 | `curl -s "${H[@]}" $T/playbook-drafts/D` | `pieces` holds, in order, kind `guide`, `{ kind: "analysis", id: A }` and `{ kind: "report", id: R, name: "VALPF43 Briefing" }` |
| 3 | Open `http://localhost:5774/conversations/K?playbook=D&piece=R` | `VALPF43 Briefing` is the selected piece of the strip; the line `Each section says where its content comes from. Numbers always come from an analysis.` shows; the panel shows the title `VALPF43 Briefing` and the headings `Summary`, `The numbers` and `For discussion` |
| 4 | Read the section `The numbers` on the outer page | The figure title `VALPF43 totals figure` and, under the figure, the line `From the analysis VALPF43 Counts · preview with Northgate Health data`, in which `VALPF43 Counts` is a link |
| 5 | Wait up to 30 s for a frame under `The numbers` that holds the text `42`, and read it | The frame shows `Total` and `42`; the outer page does not read `This piece could not be shown` |
| 6 | Read the whole panel on the outer page | The texts `::figure`, `::to-write`, `{{totals.total}}` and `The figure from the analysis` are not on screen |
| 7 | Read the sections `Summary` and `For discussion` | `The total was 42.` with the line `Written by the Assistant from the analysis VALPF43 Counts`; `VALPF43 points for the committee.` in a marked slot with the line `Left empty for the author.` |
| 8 | Press the link `VALPF43 Counts` under the figure | `VALPF43 Counts` is now the selected piece of the strip (`aria-current="true"`) and the address holds `piece=A`; the line `Each section says where its content comes from…` is no longer shown |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). The view V stays (views created for validation are not deleted).

```sh
curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D
curl -s -X DELETE "${H[@]}" $T/reports/pages/R
curl -s -X DELETE "${H[@]}" $T/analyses/A
```

Then, in `http://localhost:5774/conversations`, select the conversation K if it is still listed and delete it.
