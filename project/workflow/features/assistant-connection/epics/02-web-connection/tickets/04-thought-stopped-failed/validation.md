# Validation 04 · Thought, Stopped and Failed

Feature: `assistant-connection` · Epic: `02-web-connection` · Ticket: `04-thought-stopped-failed`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3011 pnpm --filter @titration/assistant start
services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Third, fourth and fifth commands in the background from the worktree root, one after the other: start the fourth only once the third answers on /health, because both compile into the same dist folder and starting them together breaks one of them. The third has `ANTHROPIC_API_KEY` exported; the fourth runs in a shell where `ANTHROPIC_API_KEY` is unset. Ready when: `curl -s http://localhost:3010/health` contains `"configured":true`, `curl -s http://localhost:3011/health` contains `"configured":false`, and `http://localhost:5184` answers 200.

## Preconditions

- The database is empty; the browser profile has no storage for localhost:5184.

## Steps

Inside the table a backslash-pipe (`\|`) stands for a plain pipe: when copying a script into `browser_evaluate`, write `||` where the table shows `\|\|` and `|` where it shows `\|`.

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` then `pnpm --filter @helios/ui test` | Both exit 0 |
| 2 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `Thought`, `Stopped`, `Failed` and `Retry` |
| 3 | Open http://localhost:5184; press Control+j; click "New conversation"; type `Think step by step about why a laboratory result can still be pending at discharge, then answer in two sentences.`; press Enter; wait until a `Send` button is back (up to 90 s); take a snapshot | Under the question: a button whose text matches `Thought for N s` (N a whole number ≥ 1) above the answer text, or, only if the stream carried no reasoning, no such button; no text `Stopped` or `Failed` |
| 4 | If the `Thought for` button exists, click it; take a snapshot | A block appears under the button with text (the reasoning) and `aria-expanded` is true; clicking again folds it |
| 5 | Type `Write a detailed discharge guide in forty numbered sections, one per common laboratory test that can still be pending when a patient leaves the hospital (for example blood cultures, HbA1c, thyroid panel, vitamin levels, serologies, coagulation, renal and liver panels). For each section give what the test measures, its usual turnaround time, who should follow up the result, and what to tell the patient. Write at least eighty words per section.` in the message box. Then run ONE `browser_evaluate` with this function (it presses Enter, waits for the answer to start, presses Stop and reads the result, all in the same call): `async () => { const sleep = ms => new Promise(r => setTimeout(r, ms)); const ta = document.activeElement && document.activeElement.tagName === 'TEXTAREA' ? document.activeElement : document.querySelector('textarea'); ta.focus(); ta.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', code: 'Enter', bubbles: true })); const names = () => [...document.querySelectorAll('button')].map(b => (b.getAttribute('aria-label') \|\| b.textContent \|\| '').trim()); const busy = () => /Connecting…\|Thinking…\|Consulting/.test(document.body.innerText); await sleep(500); let ready = false; for (let i = 0; i < 240; i++) { if (!busy() && names().includes('Stop')) { ready = true; break; } await sleep(250); } const stopBtn = [...document.querySelectorAll('button')].find(b => ((b.getAttribute('aria-label') \|\| b.textContent \|\| '').trim()) === 'Stop'); if (!ready \|\| !stopBtn) return { ready, stop: !!stopBtn }; stopBtn.click(); await sleep(2000); return { ready: true, stop: true, stopped: document.body.innerText.includes('Stopped'), hasSend: names().includes('Send'), hasStop: names().includes('Stop') }; }` then take a snapshot | The result has `ready: true`, `stop: true`, `stopped: true`, `hasSend: true`, `hasStop: false`; the snapshot shows, under the partial answer, a grey line reading exactly `Stopped` |
| 6 | `curl -s http://localhost:3010/conversations -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"` then `curl -s http://localhost:3010/conversations/<the one id> -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"` (the list after a reload comes from the service in ticket 03/01, so the stored turn is checked here, not the reloaded page) | The conversation has two turns; the second has `"status":"stopped"` and a non-empty `answer` |
| 7 | Stop the web server; start it again with `services__assistant__http__0=http://localhost:3011 pnpm --filter @titration/web dev --port 5184 --strictPort`; reload; press Control+j; click "New conversation"; type `Hello`; press Enter; wait 5 s; take a snapshot | Under the question a red line reads `Failed · the Assistant could not answer right now · Retry` |
| 8 | Click `Retry`; wait 5 s; take a snapshot | A second turn with the question `Hello` appears below the first, also with the `Failed` line; the first failed turn is still there |
| 9 | Search the page text for `claude`, `token` and `chat` (case-insensitive) | None found |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three background servers
docker rm -f titration-validate-pg
```
