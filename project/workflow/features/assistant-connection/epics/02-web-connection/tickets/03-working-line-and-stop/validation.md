# Validation 03 · Working line and Stop

Feature: `assistant-connection` · Epic: `02-web-connection` · Ticket: `03-working-line-and-stop`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Third and fourth commands in the background from the worktree root, `ANTHROPIC_API_KEY` exported. Ready when: `curl -s http://localhost:3010/health` contains `"database":"available"` and `"configured":true`, and `curl -s -o /dev/null -w "%{http_code}" http://localhost:5184` prints `200`.

## Preconditions

- The database is empty; the browser profile has no storage for localhost:5184.

## Steps

Inside the table a backslash-pipe (`\|`) stands for a plain pipe: when copying a script into `browser_evaluate`, write `||` where the table shows `\|\|` and `|` where it shows `\|`.

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @helios/ui check` then `pnpm --filter @helios/ui test` | Both exit 0 |
| 2 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `Connecting`, `Thinking`, `Consulting` and `Stop` |
| 3 | `grep -rnE "#[0-9a-fA-F]{6}\b" apps/web/src --include=*.tsx \| grep -v test` | No output |
| 4 | Open http://localhost:5184 in the browser; press Control+j; click "New conversation"; type `Think carefully, then write a detailed discharge guide in forty numbered sections, one per common laboratory test that can still be pending when a patient leaves the hospital. For each section give what the test measures, its usual turnaround time, who follows up the result, and what to tell the patient, at least eighty words per section.` in the message box. Then run ONE `browser_evaluate` with this function (it presses Enter and reads the panel in the same call, so no snapshot latency): `async () => { const sleep = ms => new Promise(r => setTimeout(r, ms)); const ta = document.activeElement && document.activeElement.tagName === 'TEXTAREA' ? document.activeElement : document.querySelector('textarea'); ta.focus(); ta.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', code: 'Enter', bubbles: true })); const names = () => [...document.querySelectorAll('button')].map(b => (b.getAttribute('aria-label') \|\| b.textContent \|\| '').trim()); let line = null; for (let i = 0; i < 40; i++) { const m = document.body.innerText.match(/Connecting…\|Thinking…/); if (m) { line = m[0]; break; } await sleep(250); } return { question: document.body.innerText.includes('Think carefully, then write forty'), line, stop: names().includes('Stop'), send: names().includes('Send') }; }` | The result has `question: true`, `line` equal to `Connecting…` or `Thinking…`, `stop: true` and `send: false` |
| 5 | ONE `browser_evaluate` with this function (waits until answer text has started, then presses Stop and compares the text 2 s and 5 s later, all in the same call): `async () => { const sleep = ms => new Promise(r => setTimeout(r, ms)); const names = () => [...document.querySelectorAll('button')].map(b => (b.getAttribute('aria-label') \|\| b.textContent \|\| '').trim()); const busy = () => /Connecting…\|Thinking…\|Consulting/.test(document.body.innerText); let ready = false; for (let i = 0; i < 240; i++) { if (!busy() && names().includes('Stop')) { ready = true; break; } await sleep(250); } const stopBtn = [...document.querySelectorAll('button')].find(b => ((b.getAttribute('aria-label') \|\| b.textContent \|\| '').trim()) === 'Stop'); if (!ready \|\| !stopBtn) return { ready, stop: !!stopBtn }; stopBtn.click(); await sleep(2000); const t1 = document.body.innerText; await sleep(3000); const t2 = document.body.innerText; return { ready: true, stop: true, same: t1 === t2, hasSend: names().includes('Send'), hasStop: names().includes('Stop'), length: t1.length }; }` | The result has `ready: true`, `stop: true`, `same: true`, `hasSend: true`, `hasStop: false` and `length` above 200 |
| 6 | Take a snapshot | The question and an answer are shown; the composer has a button named `Send` and none named `Stop`; no status line reading `Connecting…`, `Thinking…` or `Consulting` remains |
| 7 | `curl -s http://localhost:3010/conversations -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"` then `curl -s http://localhost:3010/conversations/<that id> -H "X-Organization-Id: northgate-health" -H "X-User-Id: andy"` | The one turn has `"status":"stopped"` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both background servers
docker rm -f titration-validate-pg
```
