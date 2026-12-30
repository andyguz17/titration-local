# Validation 03 · ECharts, the chart spec and the catalog are deleted

Feature: `analysis-page-craft` · Epic: `09-chart-catalog-removal` · Ticket: `03-delete-chart-library`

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
| 1 | `git grep -i -l echarts -- ':!docs/decisions' ':!docs/design' ':!*.md' \| wc -l` | `0` |
| 2 | `grep -c -i echarts pnpm-lock.yaml` | `0` |
| 3 | `ls packages/ui/schemas \| grep -c '^chart-'` | `0` |
| 4 | `grep -c 'Superseded by 0042' docs/decisions/0030-echarts-behind-a-chart-adapter.md` | `1` |
| 5 | `pnpm check 2>&1 \| tail -4` | Ends without error |
| 6 | `pnpm test 2>&1 \| tail -6` | Every task succeeded, none failed |
| 7 | `pnpm build 2>&1 \| tail -4` | Ends without error |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
