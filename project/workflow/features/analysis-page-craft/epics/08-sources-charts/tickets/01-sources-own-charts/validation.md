# Validation 01 · The Sources pages draw their charts without the chart catalog

Feature: `analysis-page-craft` · Epic: `08-sources-charts` · Ticket: `01-sources-own-charts`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600, mcp http://localhost:5760.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5774` prints `200`.

## Preconditions

- Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/analysis-page-craft` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline: `grep -rlE 'ChartFromSpec\|parseChartSpec' apps/web/src/pages/sources \| wc -l` | `0` |
| 2 | Offline: `pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2 && pnpm --filter @titration/web test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2` | Both `Tests` lines with `passed`, no `failed` |
| 3 | Open http://localhost:5774/data/sources and open the first Source | Its overview shows at least one chart drawn as `svg` with visible marks and axis labels |
| 4 | Toggle the theme | The chart follows the theme; no element keeps a light background in dark |
| 5 | Check the browser console messages | No error-level message |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (leave the theme light)
```
