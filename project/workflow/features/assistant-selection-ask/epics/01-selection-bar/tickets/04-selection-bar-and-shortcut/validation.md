# Validation 04 · Selection bar and shortcut

Feature: `assistant-selection-ask` · Epic: `01-selection-bar` · Ticket: `04-selection-bar-and-shortcut`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`, each server in its own terminal (PowerShell: `$env:NAME = "value"` before a command). `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

```sh
docker run --name titration-pg-selask -e POSTGRES_PASSWORD=titration -e POSTGRES_DB=titration -p 5491:5432 -d postgres:17
docker run --name assistant-pg-selask -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5492:5432 -d postgres:17
docker run -d --name titration-hfs-selask -p 5176:8080 -e HFS_DATABASE_URL=//tmp/fhir.db ghcr.io/heliossoftware/hfs:0.2.5
pnpm install --frozen-lockfile
pnpm --filter @helios/ui build
pnpm --filter @titration/titration build
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5492/assistant pnpm --filter @titration/assistant dev
ConnectionStrings__titration="Host=localhost;Port=5491;Username=postgres;Password=titration;Database=titration" Hfs__BaseUrl=http://localhost:5176 pnpm --filter @titration/titration dev
services__titration__http__0=http://localhost:5162 services__assistant__http__0=http://localhost:3010 VITE_ASSISTANT_ENABLED=true pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: `curl -s http://localhost:3010/health` answers 200; `curl -s http://localhost:5162/health` answers 200; `GET http://localhost:5184` answers 200.

## Preconditions

- Docker Desktop with Linux containers; ports 5491, 5492, 5176, 5162, 3010 and 5184 free (`netstat -ano | findstr :5162` empty before starting). Browser 1440 × 900.
- `SELECT_B8` is this browser_evaluate function, which selects one sentence of the section "Interpretation and recommended interventions" and returns the selected text: `() => { const root = document.getElementById('block-tests-pending-at-discharge-b8'); const el = [...root.querySelectorAll('li, p')].find(e => e.textContent.includes('Friday review')); const r = document.createRange(); r.selectNodeContents(el); const s = getSelection(); s.removeAllRanges(); s.addRange(r); document.dispatchEvent(new Event('selectionchange')); return s.toString(); }`
- `COLLAPSE` is: `() => { getSelection().removeAllRanges(); document.dispatchEvent(new Event('selectionchange')); return getSelection().isCollapsed; }`

- "The selection Ask button" means the button named `Ask` inside the element with `data-slot="selection-toolbar"` (the bar under the selected text). The Analysis page header has its own `Ask` button next to Publish and Run; it is not the selection Ask button and is ignored in every step.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web check` then `pnpm --filter @titration/web test --reporter=verbose` | Both exit 0; passing tests with titles containing `selection bar` and `Ask about the selection` |
| 2 | `grep -rnE "<(button|kbd)\b" apps/web/src/shell/SelectionBar.tsx | grep -v "render={"` | No line |
| 3 | Open http://localhost:5184/analyses/tests-pending-at-discharge/document; take a snapshot | No selection Ask button; the Assistant dock is closed |
| 4 | browser_evaluate `SELECT_B8`; take a snapshot | The returned text contains `Friday review`; the selection Ask button is visible, with the keys `Ctrl` and `I` next to it (`⌘` and `I` on macOS); no Comment or Assign button |
| 5 | browser_evaluate `() => { const b = [...document.querySelectorAll('button')].find(x => x.closest('[data-slot="selection-toolbar"]')); const r = b.getBoundingClientRect(); const sel = getSelection().getRangeAt(0).getBoundingClientRect(); return { below: r.top >= sel.bottom, aligned: Math.abs(r.left - sel.left) < 40 }; }` | `{ below: true, aligned: true }` |
| 6 | Click the selection Ask button; take a snapshot | The Assistant dock is open; a tab `Selected text` is active; the composer reads `On` and a chip `Selected text` with a button `Remove Selected text from context`; the composer input has focus; the selection Ask button is gone |
| 7 | Click `Remove Selected text from context`; take a snapshot | The composer chip reads `On Tests Pending at Discharge · Document`; no remove button |
| 8 | Close the Assistant (its Close button); browser_evaluate `SELECT_B8`; press `Control+i`; take a snapshot | The dock opens with a new tab `Selected text` and the chip `Selected text` |
| 9 | Close the Assistant; browser_evaluate `COLLAPSE`; press `Control+i`; take a snapshot | `true` returned; no selection Ask button; the dock stays closed |
| 10 | browser_evaluate `SELECT_B8`, then browser_evaluate `COLLAPSE`; take a snapshot | No selection Ask button |
| 11 | browser_evaluate `() => { const t = document.querySelector('#block-tests-pending-at-discharge-b8 h2, #block-tests-pending-at-discharge-b8 h3'); const r = document.createRange(); r.selectNodeContents(t); const s = getSelection(); s.removeAllRanges(); s.addRange(r); document.dispatchEvent(new Event('selectionchange')); return s.toString(); }`; take a snapshot | The returned text is the section title; no selection Ask button |
| 12 | Navigate to http://localhost:5184/analyses/tests-pending-at-discharge/editor; click the row `Interpretation and recommended interventions`; browser_evaluate `() => { const el = [...document.querySelectorAll('main li, main p')].filter(e => e.textContent.includes('Friday review')).pop(); const r = document.createRange(); r.selectNodeContents(el); const s = getSelection(); s.removeAllRanges(); s.addRange(r); document.dispatchEvent(new Event('selectionchange')); return s.toString(); }`; take a snapshot | The selection Ask button is visible under the selected text |
| 13 | Press `Control+i`; take a snapshot | The dock opens with the chip `Selected text` |
| 14 | Stop the web server; start it again without `VITE_ASSISTANT_ENABLED` (same other variables); open http://localhost:5184/analyses/tests-pending-at-discharge/document; browser_evaluate `SELECT_B8`; press `Control+i`; take a snapshot | No selection Ask button; no Assistant dock |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the three dev servers
docker rm -f titration-pg-selask assistant-pg-selask titration-hfs-selask
```
