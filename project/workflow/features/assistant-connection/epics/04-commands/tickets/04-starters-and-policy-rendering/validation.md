# Validation 04 · Starters and policy rendering

Feature: `assistant-connection` · Epic: `04-commands` · Ticket: `04-starters-and-policy-rendering`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm install --frozen-lockfile
docker run --rm -d --name titration-validate-pg -e POSTGRES_PASSWORD=validate -e POSTGRES_DB=assistant -p 5485:5432 postgres:17
ASSISTANT_SAMPLE_COMMANDS=true ASSISTANT_DATABASE_URL=postgresql://postgres:validate@localhost:5485/assistant PORT=3010 pnpm --filter @titration/assistant start
services__assistant__http__0=http://localhost:3010 pnpm --filter @titration/web dev --port 5184 --strictPort
```

Third and fourth in the background, `ANTHROPIC_API_KEY` exported. Ready when: `curl -s http://localhost:3010/health` contains `"database":"available"` and `"configured":true`, and `http://localhost:5184` answers 200.

## Preconditions

- The database is empty; the browser profile has no storage for localhost:5184.

## Steps

Inside the table a backslash-pipe (`\|`) stands for a plain pipe: when copying a script into `browser_evaluate`, write `||` where the table shows `\|\|` and `|` where it shows `\|`.

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `starters`, `Proposed in the page`, `not available to you` |
| 2 | Open http://localhost:5184; press Control+j; click "New conversation"; take a snapshot | The panel shows `Ask about this page`, the note `Answers stay here. Changes appear in the page as proposals you accept or reject.`, and two rows: `Explain what this page shows` and `List what needs attention` |
| 3 | ONE `browser_evaluate` with this function (it clicks the starter and reads the status line in the same call, so no snapshot latency): `async () => { const sleep = ms => new Promise(r => setTimeout(r, ms)); const row = [...document.querySelectorAll('button, [role=button], li, a')].find(e => (e.textContent \|\| '').trim() === 'List what needs attention'); if (!row) return { row: false }; row.click(); let line = null; for (let i = 0; i < 40; i++) { const m = document.body.innerText.match(/Consulting the de-identified sample…\|Connecting…\|Thinking…/); if (m) { line = m[0]; break; } await sleep(250); } return { row: true, line }; }` then wait until `Send` is back (up to 20 s); take a snapshot | The evaluate result has `row: true` and `line` equal to `Consulting the de-identified sample…`, `Connecting…` or `Thinking…`; the snapshot after: a status line reading `Consulting the de-identified sample…` or `Connecting…`; second: the answer lists `Riverside`, a button `Thought for N s`, and a sources line `De-identified sample · data as of 2026-10-06 <HH:MM>` where `<HH:MM>` is 04:12 UTC rendered in the browser's local zone (00:12 in America/La_Paz) and the `<time>` element's `datetime` is `2026-10-06T04:12:00Z` |
| 4 | Click `Thought for N s`; take a snapshot | A step row `Consulted the de-identified sample` or `the de-identified sample` with a time like `1.0 s` |
| 5 | Type `/propose-sample add a note`; press Enter; wait until `Send` is back (up to 20 s); take a snapshot | A box with the heading `Proposed in the page`, the title `Add a note below the chart` and its summary; no `Accept` or `Reject` control |
| 6 | In the browser run `getComputedStyle(document.querySelector('[class*="proposal"]')).borderStyle` (or the element holding `Proposed in the page`) | `dashed` |
| 7 | Stop the web server; edit nothing; restart it with the same command; in the browser go to http://localhost:5184/sources; press Control+j; click "New conversation"; take a snapshot | The starters title reads `Ask about this page`; rows `Explain what this page shows` and `List what needs attention` (both commands apply to every page) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop both background servers
docker rm -f titration-validate-pg
```
