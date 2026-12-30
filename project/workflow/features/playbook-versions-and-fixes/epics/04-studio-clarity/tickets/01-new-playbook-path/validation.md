# Validation 01 · New playbook: the path and the three steps

Feature: `playbook-versions-and-fixes` · Epic: `04-studio-clarity` · Ticket: `01-new-playbook-path`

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

No step needs the Assistant: nothing is typed in the composer.

## Preconditions

- A new playbook: open `http://localhost:5774/playbooks`, press `New playbook` and wait up to 30 s until the address is `/conversations/K?playbook=D`. Note K and D.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Take a snapshot of the panel on the right | It shows `New playbook`, `How one is made`, the heading `What you know about a topic, ready for everyone to use` and the sentence `A playbook is a reusable answer to a kind of question. You make it by asking, and the Assistant uses it for anyone at Northgate Health who asks.` The texts `No pieces yet` and `It shows here as the first piece` are not on the page |
| 2 | Evaluate `(() => { const el = document.querySelector('[role="img"][aria-label^="How a playbook is made"]'); return el && { name: el.getAttribute('aria-label'), text: el.textContent }; })()` | `name` is `How a playbook is made: you ask, it becomes a piece, you answer what only you know, you publish, and everyone who asks gets your answer`; `text` holds, in this order, `You ask`, `an analysis, a report`, `It becomes a piece`, `previewed with your data`, `You answer`, `what only you know`, `You publish`, `one version, installed`, `Everyone asks`, `and gets your answer` |
| 3 | Read the panel under the path | Three steps in this order: `01` `Ask for an analysis` with `As in any conversation. It becomes the first piece; reports are added the same way.` and `Which tests are most often still pending at discharge?`; `02` `Answer what only you know` with `The Assistant writes the Guide from the pieces and asks you what it cannot work out.` and `From what share of send-outs should I call it high?`; `03` `Publish` with `From then on the Assistant uses it whenever someone asks a question it answers.` and `Anyone asking about pending tests gets your analysis, read your way`. None of the three examples is a button or a link |
| 4 | Evaluate `(() => { const a = document.querySelector('[role="img"][aria-label^="How a playbook is made"]').getAnimations({ subtree: true }); return { n: a.length, css: a.every(x => x.constructor.name === 'CSSAnimation'), endless: a.every(x => x.effect.getComputedTiming().iterations === Infinity) }; })()` | `n` is 5 or more; `css` is true; `endless` is true. (If the browser reports `prefers-reduced-motion: reduce`, `n` is 0 instead and that is a pass for this step) |
| 5 | Evaluate `(() => { const el = document.querySelector('[role="img"][aria-label^="How a playbook is made"] text'); const root = document.documentElement; const before = getComputedStyle(el).fill; root.classList.toggle('dark'); const after = getComputedStyle(el).fill; root.classList.toggle('dark'); return { before, after }; })()` | `before` and `after` are two different colours (the path follows the theme) |
| 6 | Read the strip and the header | The strip holds `Guide for the Assistant` (`Always`) and `Add an analysis or a report` only; the button `Publish` is disabled |
| 7 | `curl -s -X POST "${H[@]}" $T/analyses/pages -d '{"title":"VALPF41 Counts","conversationId":"K","origin":{"kind":"assistant"}}'` (note `id` as A), then `curl -s -X PUT "${H[@]}" $T/analyses/A/page -d '{"source":"import { AnalysisPage, Stat } from \"@helios/ui/page\";\nexport default function Page() {\n  return <AnalysisPage title=\"VALPF41 Counts\"><Stat label=\"Total\" value=\"42\" /><Stat label=\"Second\" value=\"7\" /></AnalysisPage>;\n}\n","change":"First draft"}'`, then reload `http://localhost:5774/conversations/K?playbook=D` | 201 and 200. The strip shows `VALPF41 Counts`; the heading `What you know about a topic, ready for everyone to use`, the text `How one is made` and the image named `How a playbook is made…` are not on the page |
| 8 | `curl -s -o /dev/null -w '%{http_code}' -X DELETE "${H[@]}" $T/playbook-drafts/D/pieces/analysis/A`, then reload `http://localhost:5774/conversations/K?playbook=D` | `200`. The strip no longer shows `VALPF41 Counts`; the heading `What you know about a topic, ready for everyone to use` and the image named `How a playbook is made…` show again |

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
