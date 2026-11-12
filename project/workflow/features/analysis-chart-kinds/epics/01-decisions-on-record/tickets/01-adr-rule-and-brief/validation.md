# Validation 01 · ADR, rule 10 and the Analysis brief

Feature: `analysis-chart-kinds` · Epic: `01-decisions-on-record` · Ticket: `01-adr-rule-and-brief`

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
| 1 | `ls docs/decisions/ | grep '^0030'` | One line: `0030-echarts-behind-a-chart-adapter.md` |
| 2 | `grep -c '0012' docs/decisions/0030-echarts-behind-a-chart-adapter.md; grep -ci 'adapter' docs/decisions/0030-echarts-behind-a-chart-adapter.md; grep -c '0030' docs/decisions/0012-helios-ui-component-library.md` | Three numbers, each 1 or more |
| 3 | `grep -n '^10\. ' AGENTS.md \| grep -c 'catalog.*gallery\|gallery.*catalog'` | `1` |
| 4 | `grep -n '2026-11-10' docs/design/modules/02-analysis/brief.md \| grep -ci 'gallery'` and `grep -ci 'echarts' docs/design/modules/02-analysis/brief.md` | First is 1 or more; second is `0` |
| 5 | `grep -E '^\| (18\|158) \|' docs/design/05-pending.md \| grep -c 'done 2026-11-10'` | `2` |
| 6 | `awk '/^## /{h=$0} /issues\/97/{print h}' ROADMAP.md` | Every printed line contains `Now`; at least one line is printed; none contains `Next` |
| 7 | `grep -ci 'histogram' docs/design/01-design-system.md; grep -ci 'box plot' docs/design/01-design-system.md` | Two numbers, each 1 or more |
| 8 | `git diff --name-only origin/main...HEAD; git status --porcelain` and look at the paths | Every path starts with `docs/`, or is `AGENTS.md` or `ROADMAP.md` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
