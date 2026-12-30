# Validation 04 · A draft says its versions

Feature: `playbook-versions-and-fixes` · Epic: `04-studio-clarity` · Ticket: `04-draft-versions`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

Shell preamble (typed once per shell):

```sh
T=http://localhost:5762; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
ver() { curl -s "${H[@]}" $T/analyses/$1 | python3 -c 'import json,sys; print(json.load(sys.stdin)["version"])'; }
page() { curl -s -o /dev/null -w '%{http_code}\n' -X PUT "${H[@]}" $T/analyses/$1/page -d "{\"source\":\"import { AnalysisPage, Stat } from \\\"@helios/ui/page\\\";\\nexport default function Page() {\\n  return <AnalysisPage title=\\\"$2\\\"><Stat label=\\\"Total\\\" value=\\\"$3\\\" /><Stat label=\\\"Second\\\" value=\\\"7\\\" /></AnalysisPage>;\\n}\\n\",\"change\":\"$4\"}"; }
```

No step needs the Assistant and nothing is published: never type in the composer and never press `Publish`. The strip, the header and the line above the strip are on the outer page (not inside the frame of the analysis).

## Preconditions

- A new playbook: open `http://localhost:5774/playbooks`, press `New playbook` and wait up to 30 s until the address is `/conversations/K?playbook=D`. Note K and D.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Read the header of the panel on the right | Under the playbook's name: `Playbook · draft, not published · will be version 1.0.0`. No version selector shows under the header (nothing reads `People get`) |
| 2 | `curl -s -X POST "${H[@]}" $T/analyses/pages -d '{"title":"VALPF44 Counts","conversationId":"K","origin":{"kind":"assistant"}}'` (note `id` as A); `page A "VALPF44 Counts" 42 "First draft"`; `ver A` (note it as N) | 201; `200`; N is a whole number, 1 or more |
| 3 | Reload `http://localhost:5774/conversations/K?playbook=D` | The header still reads `Playbook · draft, not published · will be version 1.0.0`. In the strip `VALPF44 Counts` is the selected piece and reads `Analysis · version N`. The line above the strip reads `Version N · preview with Northgate Health data` |
| 4 | Evaluate `[...document.querySelectorAll('p,span,div')].filter(e => e.children.length === 0 && e.textContent.trim() === 'Preview with Northgate Health data').length` | `0` |
| 5 | `page A "VALPF44 Counts" 43 "Second draft"`; `ver A` (note it as M); reload the page | `200`; M is greater than N. The strip reads `Analysis · version M` for `VALPF44 Counts` and the line reads `Version M · preview with Northgate Health data`; nothing reads `version N` any more |
| 6 | `curl -s -X POST "${H[@]}" $T/analyses/pages -d '{"title":"VALPF44 Second","conversationId":"K","origin":{"kind":"assistant"}}'` (note `id` as B); `page B "VALPF44 Second" 5 "First draft"`; `ver B` (note it as P); open `http://localhost:5774/conversations/K?playbook=D&piece=A` | 201; `200`. The strip shows `VALPF44 Counts` selected with `Analysis · version M` and `VALPF44 Second` with `Analysis · version P`; the line reads `Version M · preview with Northgate Health data` |
| 7 | Press `VALPF44 Second` in the strip | The line reads `Version P · preview with Northgate Health data` |
| 8 | `curl -s -X POST "${H[@]}" $T/reports/pages -d '{"title":"VALPF44 Briefing","conversationId":"K","analysisId":"A"}'` (note `id` as R); open `http://localhost:5774/conversations/K?playbook=D&piece=R` | 201. The strip shows `VALPF44 Briefing` with `Report` (no version); the line reads `Each section says where its content comes from. Numbers always come from an analysis.`; the header still reads `Playbook · draft, not published · will be version 1.0.0` |
| 9 | Press `Guide for the Assistant` in the strip | It reads `Always`; no line starting `Version` shows above the strip |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE "${H[@]}" $T/playbook-drafts/D
curl -s -X DELETE "${H[@]}" $T/reports/pages/R
curl -s -X DELETE "${H[@]}" $T/analyses/B
curl -s -X DELETE "${H[@]}" $T/analyses/A
```

Then, in `http://localhost:5774/conversations`, select the conversation K if it is still listed and delete it.
