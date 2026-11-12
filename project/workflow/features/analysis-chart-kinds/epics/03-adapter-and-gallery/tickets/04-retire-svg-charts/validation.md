# Validation 04 · Retire the own-SVG charts

Feature: `analysis-chart-kinds` · Epic: `03-adapter-and-gallery` · Ticket: `04-retire-svg-charts`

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
| 1 | `ls packages/ui/src/components/chart/ \| grep -cE '^(line-chart\.tsx\|bar-chart\.tsx\|chart-geometry\.ts)$'` | `0` |
| 2 | `grep -rIlE 'LineChart\|StackedBarChart\|chartRecipes\|defaultRecipes' packages/ui/src apps/web/src \| grep -v 'recharts.tsx'` | No output |
| 3 | `grep -c 'ChartFromSpec' .agents/skills/ui/SKILL.md; grep -c 'Charts/Catalog' .agents/skills/ui/SKILL.md; grep -c 'Charts/Catalog' packages/ui/README.md; grep -c 'StackedBarChart' .agents/skills/ui/SKILL.md packages/ui/README.md` | First three numbers are 1 or more; the last two counts are `0` |
| 4 | `pnpm --filter @helios/ui check; echo exit=$?` and `pnpm --filter @helios/ui test; echo exit=$?` | Both end with `exit=0` |
| 5 | `pnpm --filter @titration/web check; echo exit=$?` and `pnpm --filter @titration/web test; echo exit=$?` | Both end with `exit=0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
