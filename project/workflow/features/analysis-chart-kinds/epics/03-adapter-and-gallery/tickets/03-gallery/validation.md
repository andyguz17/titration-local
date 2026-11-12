# Validation 03 · Gallery of chart kinds

Feature: `analysis-chart-kinds` · Epic: `03-adapter-and-gallery` · Ticket: `03-gallery`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 1 is up (the orchestrator starts it with stack.py). Web http://localhost:5274, titration http://localhost:5262, assistant http://localhost:3100, Storybook http://localhost:6106.
```

Ready when: `GET http://localhost:6106/iframe.html` answers 200.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | For each id in `line area stacked-area bar stacked-bar horizontal-bar bar-line scatter bubble histogram box-plot heatmap funnel waterfall control`: navigate to `http://localhost:6106/iframe.html?id=charts-catalog--<id>&viewMode=story`, wait up to 15 s for an `svg`, then one `browser_evaluate`: `() => ({w: Math.max(0,...[...document.querySelectorAll('svg')].map(s=>s.getBoundingClientRect().width)), bad: document.body.innerText.includes('could not be drawn')})` | For all fifteen: `w` greater than 300 and `bad` false |
| 2 | Navigate to `http://localhost:6106/iframe.html?id=charts-catalog--all-kinds&viewMode=story`, wait up to 20 s, then `browser_evaluate`: `() => ({n: [...document.querySelectorAll('svg')].filter(s=>s.getBoundingClientRect().width>300).length, t: document.body.innerText})` | `n` is 15 or more; `t` contains each of: line, area, stacked-area, bar, stacked-bar, horizontal-bar, bar-line, scatter, bubble, histogram, box-plot, heatmap, funnel, waterfall, control; `t` does not contain `could not be drawn` |
| 3 | Navigate to `http://localhost:6106/iframe.html?id=charts-catalog--all-kinds-dark&viewMode=story`, wait up to 20 s, then `browser_evaluate`: `() => {const s=[...document.querySelectorAll('svg')].filter(x=>x.getBoundingClientRect().width>300);let e=s[0],bg='';while(e){const c=getComputedStyle(e).backgroundColor;if(c&&c!=='rgba(0, 0, 0, 0)'&&c!=='transparent'){bg=c;break}e=e.parentElement}const m=bg.match(/\d+/g)||[255,255,255];return {n:s.length,sum:(+m[0])+(+m[1])+(+m[2])}}` | `n` is 15 or more; `sum` is below 200 |
| 4 | In a shell in `/home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds`: `pnpm --filter @helios/ui check; echo exit=$?` | Last line `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
