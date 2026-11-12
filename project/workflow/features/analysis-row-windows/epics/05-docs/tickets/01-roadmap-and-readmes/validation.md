# Validation 01 · The roadmap line and a pass over the READMEs

Feature: `analysis-row-windows` · Epic: `05-docs` · Ticket: `01-roadmap-and-readmes`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-row-windows.
```

Ready when: `ls ROADMAP.md` prints the path.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `git diff origin/main -- ROADMAP.md \| grep '^+' \| grep -c '#116'` | `1` |
| 2 | `git diff origin/main -- ROADMAP.md \| grep '^+' \| grep '#116' \| grep -c -i 'rows'` | `1` |
| 3 | `grep -n -i 'last updated' ROADMAP.md \| head -1` | The line carries today's date (compare with `date +%F`) |
| 4 | `grep -c 'AnalysisRuns__RowWindowRows' services/titration/README.md; grep -c '/rows' services/titration/README.md` | Both `1` or more |
| 5 | `grep -rl 'HFS_SOF_SQLQUERY_MAX_ROWS' infra/compose \| wc -l` | `2` or more (the Compose file and its README or `.env.example`) |
| 6 | `grep -n 'TableVirtualBody' packages/ui/README.md \| grep -c -i 'total'` | `1` or more |
| 7 | `grep -c -i 'sample' services/mcp/README.md; grep -c -i 'row window' apps/web/README.md` | Both `1` or more |
| 8 | `grep -n -i 'every stored row\|whole table\|all rows' services/titration/README.md apps/web/README.md \| grep -v -i 'csv\|compute\|chart\|keep' \| wc -l` | `0` |
| 9 | `git status --short \| grep -v 'README.md\|ROADMAP.md\|.env.example' \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
