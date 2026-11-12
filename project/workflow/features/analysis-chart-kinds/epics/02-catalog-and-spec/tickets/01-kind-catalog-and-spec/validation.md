# Validation 01 · Kind catalog and spec

Feature: `analysis-chart-kinds` · Epic: `02-catalog-and-spec` · Ticket: `01-kind-catalog-and-spec`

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
| 1 | `pnpm --filter @helios/ui check; echo exit=$?` | Last line `exit=0` |
| 2 | `node -e "const s=JSON.stringify(require('./packages/ui/schemas/chart-spec.v1.json'));const k=[...new Set([...s.matchAll(/\"kind\":\{[^}]*\"const\":\"([a-z-]+)\"/g)].map(m=>m[1]))].sort();console.log(k.length,k.join(','))"` | `15 area,bar,bar-line,box-plot,bubble,control,funnel,heatmap,histogram,horizontal-bar,line,scatter,stacked-area,stacked-bar,waterfall` |
| 3 | `node -e "const c=require('./packages/ui/schemas/chart-catalog.v1.json');console.log(c.schemaVersion,c.kinds.length,[...new Set(c.kinds.map(k=>k.shape))].sort().join(','),c.kinds.every(k=>k.kind&&k.shape&&k.use&&k.requires&&String(k.requires).length>0))"` | `1 15 control,distribution,matrix,points,series,steps true` |
| 4 | `grep -ci 'echarts' packages/ui/schemas/chart-spec.v1.json packages/ui/schemas/chart-catalog.v1.json` | Both counts are `0` |
| 5 | `cp packages/ui/schemas/chart-catalog.v1.json /tmp/cat.bak && echo ' ' >> packages/ui/schemas/chart-catalog.v1.json && pnpm --filter @helios/ui check; echo exit=$?; cp /tmp/cat.bak packages/ui/schemas/chart-catalog.v1.json` | `exit=` followed by a number that is not 0 |
| 6 | `pnpm --filter @helios/ui check; echo exit=$?` | Last line `exit=0` |
| 7 | `pnpm --filter @helios/ui exec vitest run src/components/chart/chart-spec; echo exit=$?` | Last line `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/cat.bak
```
