# Validation 04 · Tool texts, comments, READMEs and the ADR say PostgreSQL

Feature: `hfs-native-sql-run` · Epic: `01-postgresql-dialect` · Ticket: `04-assistant-texts-docs-adr`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Addresses, shell variables and recipes: /home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5360/health` prints `200`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | M `initialize`, then M with `{"jsonrpc":"2.0","id":2,"method":"tools/list"}`; read the entry `hfs_run_sql` | Its `description` contains `PostgreSQL` and does not contain `SQLite`; the description of its `sql` argument does not contain `SQLite` |
| 2 | `cd $W && grep -rn "SQLite dialect" services/mcp --include=*.cs --include=*.md \| grep -v "/bin/\|/obj/" \| wc -l` | `0` |
| 3 | `cd $W && git diff --name-status origin/main -- docs/decisions \| grep "^A"` | Exactly one added file, named `docs/decisions/NNNN-<words>.md` with a four-digit number |
| 4 | Open that file | It has `**Status:** Proposed`, names `hfs#2958` or the HFS pull request 2958, says PostgreSQL is the dialect, says the SQL check is done by PostgreSQL without running the statement, and has an "Alternatives considered" section with at least two entries |
| 5 | `cd $W && grep -c "<the number of step 3>" docs/decisions/README.md` | 1 or more |
| 6 | `cd $W && for n in 0023 0031 0035; do git diff origin/main -- docs/decisions/$n-*.md \| grep -c "^+.*<the number of step 3>"; done` | Three numbers, each 1 or more |
| 7 | `cd $W && git diff origin/main -- docs/decisions/0023-*.md docs/decisions/0031-*.md docs/decisions/0035-*.md \| grep -c "^-[^-]"` | `0` (nothing removed, only added) |
| 8 | `cd $W && grep -c "SQLite itself" services/titration/README.md` | `0` |
| 9 | `cd $W && source /home/andres/Helios/titration/.claude/toolchain/env.sh && pnpm --filter @titration/mcp test 2>&1 \| tail -5` | The run ends with 0 failed |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
