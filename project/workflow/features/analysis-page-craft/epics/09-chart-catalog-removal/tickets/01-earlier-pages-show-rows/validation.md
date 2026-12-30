# Validation 01 · Pages of the earlier design show a chart's rows as a table

Feature: `analysis-page-craft` · Epic: `09-chart-catalog-removal` · Ticket: `01-earlier-pages-show-rows`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-page-craft, every command with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin`.
```

Ready when: `pnpm install --frozen-lockfile` exits 0.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `git grep -l -E 'ChartFromSpec\|parseChartSpec\|validateChartData' -- apps packages/ui/src ':!packages/ui/src/components/chart' \| wc -l` | `0` |
| 2 | `pnpm --filter @titration/web check 2>&1 \| tail -2 && pnpm --filter @titration/web test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2` | The check ends without error; `Tests` line with `passed`, no `failed` |
| 3 | `pnpm --filter @helios/ui check 2>&1 \| tail -2 && pnpm --filter @helios/ui test 2>&1 \| grep -E 'Tests +\|failed' \| tail -2` | The check ends without error; `Tests` line with `passed`, no `failed` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
