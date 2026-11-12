# Validation 01 · ADR: the code service

Feature: `code-editor-assist` · Epic: `01-design-fold` · Ticket: `01-code-service-adr`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/code-editor-assist.
```

Ready when: the worktree folder exists.

## Preconditions

- none

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `ls docs/decisions | grep -i "code-service"` | exactly one file name, starting with four digits |
| 2 | `grep -c "saved as written" docs/decisions/*code-service*.md` and `grep -c "every door" docs/decisions/*code-service*.md` | each prints 1 or more |
| 3 | `grep -il "ruff" docs/decisions/*code-service*.md && grep -il "sqlparse" docs/decisions/*code-service*.md && grep -il "0029" docs/decisions/*code-service*.md` | the file name is printed three times |
| 4 | `grep -ci "sqlglot\|sqlfluff\|sql-formatter\|monaco" docs/decisions/*code-service*.md` | 4 or more |
| 5 | `grep -c "30 seconds" docs/decisions/*code-service*.md` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
