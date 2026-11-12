# Validation 02 · Data rules by shape

Feature: `analysis-chart-kinds` · Epic: `02-catalog-and-spec` · Ticket: `02-data-rules-by-shape`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds rev-parse --abbrev-ref HEAD` prints `feat/analysis-chart-kinds`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `node -e "const c=require('./packages/ui/schemas/chart-data-cases.v1.json').cases;const K='area,bar,bar-line,box-plot,bubble,control,funnel,heatmap,histogram,horizontal-bar,line,scatter,stacked-area,stacked-bar,waterfall'.split(',');console.log(K.filter(k=>!c.some(x=>x.spec.kind===k&&x.issues.length===0)).join(',')||'none',K.filter(k=>!c.some(x=>x.spec.kind===k&&x.issues.length>0)).join(',')||'none')"` | `none none` |
| 2 | `node -e "const c=require('./packages/ui/schemas/chart-data-cases.v1.json');console.log(c.schemaVersion,c.cases.length>=63,c.cases.some(x=>x.name==='A line chart with healthy rows can be drawn'&&x.issues.length===0))"` | `1 true true` |
| 3 | `git show origin/main:packages/ui/schemas/chart-data-cases.v1.json > /tmp/cases.old.json && node -e "const o=require('/tmp/cases.old.json').cases,n=require('./packages/ui/schemas/chart-data-cases.v1.json').cases;console.log(o.filter(a=>!n.some(b=>b.name===a.name&&JSON.stringify(b.issues)===JSON.stringify(a.issues))).length)"` | `0` |
| 4 | `pnpm --filter @helios/ui exec vitest run src/components/chart; echo exit=$?` | Last line `exit=0` |
| 5 | `pnpm --filter @helios/ui check; echo exit=$?` | Last line `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/cases.old.json
```
