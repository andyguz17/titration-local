# Validation 01 · Adapter, theme and the series kinds

Feature: `analysis-chart-kinds` · Epic: `03-adapter-and-gallery` · Ticket: `01-adapter-theme-and-series-kinds`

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
| 2 | `pnpm --filter @helios/ui test; echo exit=$?` | Last line `exit=0` |
| 3 | `grep -rIlE "from ['\"]echarts|import\(['\"]echarts|require\(['\"]echarts" packages apps services --include=*.ts --include=*.tsx --include=*.mjs --include=*.js --exclude-dir=node_modules --exclude-dir=dist --exclude-dir=storybook-static \| grep -v '^packages/ui/src/components/chart/echarts/'` | No output |
| 4 | `ls packages/ui/src/components/chart/echarts/ \| wc -l` | A number, 1 or more |
| 5 | `grep -rInE '#[0-9a-fA-F]{3,8}\b\|rgba?\(' packages/ui/src/components/chart/echarts/ --include=*.ts --include=*.tsx \| grep -v '\.test\.'` | No output |
| 6 | `pnpm --filter @helios/ui exec vitest run --reporter=verbose src/components/chart/echarts > /tmp/adapter.txt 2>&1; echo exit=$?; for k in line area stacked-area bar stacked-bar horizontal-bar bar-line; do grep -c -- "$k" /tmp/adapter.txt; done` | `exit=0`, then seven numbers, each 1 or more |
| 7 | `node -e "console.log(!!require('./packages/ui/package.json').dependencies.echarts)"` | `true` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/adapter.txt
```
