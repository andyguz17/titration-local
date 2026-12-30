# Validation 02 · The Add button offers two ways to start

Feature: `playbook-versions-and-fixes` · Epic: `04-studio-clarity` · Ticket: `02-add-button`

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

No step sends a message: never press Enter in the composer and never press Send. The composer is the text box named `Message to the Assistant`. `COMPOSER` below means evaluating `(() => { const el = document.activeElement; return { box: el.tagName, text: el.value, placeholder: el.getAttribute('placeholder') }; })()`.

## Preconditions

- A new playbook: open `http://localhost:5774/playbooks`, press `New playbook` and wait up to 30 s until the address is `/conversations/K?playbook=D`. Note K and D.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Press `Add an analysis or a report` in the strip, then COMPOSER | `box` is `TEXTAREA`, `text` is empty, `placeholder` is `Describe the analysis or the report to add` |
| 2 | Take a snapshot of the conversation column | The line `What should I add? Say it in your own words, or start from one of these.` and a group named `You could ask next` with exactly one button, `Add an analysis`; there is one such group on the page |
| 3 | `curl -s -X POST "${H[@]}" $T/analyses/pages -d '{"title":"VALPF42 Counts","conversationId":"K","origin":{"kind":"assistant"}}'` (note `id` as A), then `curl -s -X PUT "${H[@]}" $T/analyses/A/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALPF42 Counts\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"First draft"}'`, then reload `http://localhost:5774/conversations/K?playbook=D` | 201 and 200. The strip shows `VALPF42 Counts`. The line `What should I add?…` and the group `You could ask next` are not on the page; the composer's placeholder reads `Say what the playbook should show or let people choose` |
| 4 | Press `Add an analysis or a report`, then take a snapshot | The group `You could ask next` has exactly two buttons: `Add an analysis` and `Add a report people can make from VALPF42 Counts`; the line `What should I add? Say it in your own words, or start from one of these.` shows; the button `Add an analysis or a report` is pressed (`aria-pressed="true"`) |
| 5 | Press `Add a report people can make from VALPF42 Counts`, then COMPOSER | `box` is `TEXTAREA` and `text` is `Add a report people can make from VALPF42 Counts` |
| 6 | Wait 5 s, take a snapshot, and run `curl -s "${H[@]}" $T/playbook-drafts/D` | The conversation shows no message of the person holding `Add a report people can make from`, nothing reads `Being made` and the composer shows Send, not Stop. `pieces` has exactly two entries: kind `guide` and `{ kind: "analysis", id: A }` |
| 7 | Press `Add an analysis`, then COMPOSER | `text` is `Add an analysis of ` (with the space at the end); `box` is `TEXTAREA` |
| 8 | Select everything in the composer and delete it (do not press Enter), then reload the page | After the reload the line `What should I add?…` and the group `You could ask next` are not on the page and the composer's placeholder reads `Say what the playbook should show or let people choose` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D
curl -s -X DELETE "${H[@]}" $T/analyses/A
```

Then, in `http://localhost:5774/conversations`, select the conversation K if it is still listed and delete it.
