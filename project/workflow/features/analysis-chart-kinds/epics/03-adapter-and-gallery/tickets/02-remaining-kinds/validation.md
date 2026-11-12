# Validation 02 · The remaining eight kinds

Feature: `analysis-chart-kinds` · Epic: `03-adapter-and-gallery` · Ticket: `02-remaining-kinds`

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
| 1 | `pnpm --filter @helios/ui exec vitest run --reporter=verbose src/components/chart > /tmp/adapter.txt 2>&1; echo exit=$?; for k in area bar bar-line box-plot bubble control funnel heatmap histogram horizontal-bar line scatter stacked-area stacked-bar waterfall; do grep -c -- "$k" /tmp/adapter.txt; done` | `exit=0`, then fifteen numbers, each 1 or more |
| 2 | `grep -c 'could not be drawn' /tmp/adapter.txt` | Any number; then run `grep -ciE 'every valid case draws|valid cases draw' /tmp/adapter.txt` and expect 1 or more (the test of acceptance 2 ran) |
| 3 | `grep -rIlE "from ['\"]echarts|import\(['\"]echarts|require\(['\"]echarts" packages apps services --include=*.ts --include=*.tsx --include=*.mjs --include=*.js --exclude-dir=node_modules --exclude-dir=dist --exclude-dir=storybook-static \| grep -v '^packages/ui/src/components/chart/echarts/'` | No output |
| 4 | `grep -rInE '#[0-9a-fA-F]{3,8}\b\|rgba?\(' packages/ui/src/components/chart/echarts/ --include=*.ts --include=*.tsx \| grep -v '\.test\.'` | No output |
| 5 | `pnpm --filter @helios/ui check; echo exit=$?` and `pnpm --filter @helios/ui test; echo exit=$?` | Both end with `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/adapter.txt
```
