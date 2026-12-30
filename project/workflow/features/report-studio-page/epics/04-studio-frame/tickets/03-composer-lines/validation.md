# Validation 03 · The composer's lines

Feature: `report-studio-page` · Epic: `04-studio-frame` · Ticket: `03-composer-lines`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5974` prints `200`. Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/report-studio-page`.

## Preconditions

- The browser window is 1440 px wide and 900 px high.
- A conversation K with a saved analysis A and a report R, made through the product: open `http://localhost:5974`, send (Enter once) `Analyse tests pending at discharge: four numbers, a chart by week and a table of the tests most often pending.` and wait, up to 300 s, until the composer's send button is no longer Stop and the panel named `Analysis` is on the right (if the Assistant offers options first, choose the first one and wait again). Note A from `analysis=A` in the address. Press `Save to Library`, then `Create report`, and wait, up to 180 s, until the panel named `Report` is on the right and the address holds `report=`. Note K from `/conversations/K` and R from `report=R`.
- Send messages with Enter once; never click the send button while a turn runs (it is Stop).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | In the worktree run `pnpm --filter @titration/web test` | Exit 0 |
| 2 | Open `http://localhost:5974/conversations/K?report=R`, wait for the panel named `Report` and until no turn runs (the send button is not Stop) | The panel shows the report |
| 3 | Read the placeholder of the box `Message to the Assistant` | Exactly `Say what the report should say, or what to add from the analysis` |
| 4 | Evaluate `[...document.querySelectorAll('[data-slot=composer] p')].map(e => e.textContent.trim())` | The list has one entry only, exactly `A report is made from one analysis. It changes only what the report shows, never the analysis.` |
| 5 | Evaluate `(() => { const b = document.querySelector('[data-slot=composer-box]').getBoundingClientRect(); const p = [...document.querySelectorAll('[data-slot=composer] p')].find(e => e.textContent.trim().startsWith('A report is made from one analysis')); return p.getBoundingClientRect().top >= b.bottom; })()` | `true` (the line is under the box) |
| 6 | Type `VALCL draft` in the box without sending, then empty it | While there is text the placeholder is hidden; emptied, it reads the text of step 3 again |
| 7 | Press `Close` in the report's header | The placeholder is no longer the text of step 3 and no line under the composer reads the text of step 4 |
| 8 | In the conversation press the row of the report (its line reads `Report`) | The placeholder and the line of steps 3 and 4 are back |
| 9 | Press `Back to the analysis` | The panel named `Analysis` is on the right; the placeholder reads `Ask, or say what to change on the right`; no line reads the text of step 4 |
| 10 | Open `http://localhost:5974/conversations/K?report=R`, send (Enter once) `Reply with the single word ready.` and read the placeholder while the send button is Stop | `Add something while it works`; when the turn ends (up to 120 s) the placeholder is the text of step 3 again and step 4 gives the same one-entry list |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/reports/pages/R
curl -s -X DELETE -H 'X-Organization-Id: northgate-health' http://localhost:5962/analyses/A
curl -s -X POST -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -d '{"ids":["K"]}' http://localhost:5974/api/assistant/conversations/delete
```

R, A and K written out.
