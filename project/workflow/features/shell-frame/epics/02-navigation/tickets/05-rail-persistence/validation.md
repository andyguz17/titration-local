# Validation 05 · Rail persistence

Feature: `shell-frame` · Epic: `02-navigation` · Ticket: `05-rail-persistence`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev --port 5184 --strictPort
```

Ready when: GET http://localhost:5184 answers 200.

## Preconditions

- Browser width 1440 × 900. Site storage cleared: open http://localhost:5184/, evaluate `localStorage.clear()`, reload.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/web test --reporter=verbose` | Exit code 0; output names a test file containing `shell` |
| 2 | Evaluate `(() => { let e = document.querySelector('a[aria-current="page"]'), w = 0; while (e && e !== document.body) { const r = e.getBoundingClientRect(); if (r.left <= 1 && r.width < innerWidth / 2) w = Math.max(w, Math.round(r.width)); e = e.parentElement; } return w; })()` | `295` |
| 3 | Find the sidebar rail control (a button with an accessible name "Toggle Sidebar" or the element with `data-sidebar="rail"`) and click it | — |
| 4 | Repeat the evaluation of step 2 | `76` |
| 5 | Evaluate `(() => { const a = document.querySelector('a[aria-current="page"]'); const w = document.createTreeWalker(a, NodeFilter.SHOW_TEXT); let shown = ''; for (let n = w.nextNode(); n; n = w.nextNode()) { if (!n.textContent.trim()) continue; let L = -1e9, R = 1e9, T = -1e9, B = 1e9, hidden = false; for (let p = n.parentElement; p && p !== document.body; p = p.parentElement) { const cs = getComputedStyle(p); if ([cs.display === 'none', cs.visibility === 'hidden', cs.opacity === '0', cs.clip === 'rect(0px, 0px, 0px, 0px)', cs.clipPath === 'inset(50%)'].includes(true)) hidden = true; if ([cs.overflow, cs.overflowX].some(v => v !== 'visible')) { const r = p.getBoundingClientRect(); L = Math.max(L, r.left); R = Math.min(R, r.right); T = Math.max(T, r.top); B = Math.min(B, r.bottom); } } if (hidden) continue; const rg = document.createRange(); rg.selectNodeContents(n); const r = rg.getBoundingClientRect(); if (Math.min(r.right, R) - Math.max(r.left, L) > 2 && Math.min(r.bottom, B) - Math.max(r.top, T) > 2) shown += n.textContent.trim(); } return shown; })()` | `` (empty: no label is visibly painted in the rail; text clipped by any ancestor including its own span, hidden, or screen-reader only (`sr-only`) does not count) |
| 6 | Evaluate `localStorage.getItem('titration.shell')` | Contains `"sidebar":"collapsed"` |
| 7 | Reload and repeat the evaluation of step 2 | `76` |
| 8 | Click the rail control again and repeat step 2 | `295` |
| 9 | Evaluate `localStorage.getItem('titration.shell')` | Contains `"sidebar":"expanded"` |
| 10 | Press `Control+b`, then repeat step 2 | `295` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server started in Setup
```
