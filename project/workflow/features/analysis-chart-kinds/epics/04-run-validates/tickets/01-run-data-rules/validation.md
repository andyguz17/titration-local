# Validation 01 · Run data rules by shape

Feature: `analysis-chart-kinds` · Epic: `04-run-validates` · Ticket: `01-run-data-rules`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds.
```

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/analysis-chart-kinds rev-parse --abbrev-ref HEAD` prints `feat/analysis-chart-kinds`.

## Preconditions

- Docker is running (the titration tests start their own PostgreSQL container).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/titration test > /tmp/tit.txt 2>&1; echo exit=$?` | `exit=0` |
| 2 | `grep -ciE 'failed: +[1-9]' /tmp/tit.txt` | `0` |
| 3 | `grep -cE '"(line\|bar\|stacked-bar)"' services/titration/Titration.Application/Analyses/Runs/Execution/ChartDataRules.cs` | `0` |
| 4 | `grep -ci 'echarts' -r services/titration --include=*.cs --include=*.md \| grep -v ':0$'` | No output |
| 5 | `node -e "const c=require('./packages/ui/schemas/chart-data-cases.v1.json').cases;console.log(new Set(c.map(x=>x.spec.kind)).size)"` | `15` or more (16 when the unknown kind `pie` has a case) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/tit.txt
```
