# Validation 01 · Testing matrix T4 and the ROADMAP lines

Feature: `analysis-delete` · Epic: `05-docs` · Ticket: `01-matrix-roadmap-readmes`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/analysis-delete.
```

Ready when: the folder exists.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -n '^| 4\.8 |\|^| 4\.13 |' docs/testing/MANUAL_TESTING_MATRIX.md \| grep -c 'TODO'` | `0` |
| 2 | `grep -c 'delete: TODO' docs/testing/MANUAL_TESTING_MATRIX.md` | `0` |
| 3 | `grep -n '^| 4\.8 |' docs/testing/MANUAL_TESTING_MATRIX.md \| grep -c 'This cannot be undone'` | `1` |
| 4 | `grep -c 'Deprecate it first' docs/testing/MANUAL_TESTING_MATRIX.md` | `1` or more |
| 5 | `grep -n '^| 4\.13 |' docs/testing/MANUAL_TESTING_MATRIX.md \| grep -ci 'plan'` | `1` |
| 6 | `grep -n '^| 4\.8 |' docs/testing/MANUAL_TESTING_MATRIX.md \| grep -ci 'reports and hooks'` | `0` |
| 7 | `python3 -c "t=open('ROADMAP.md',encoding='utf-8').read(); i=t.index('Next ·'); s=t[:i]; n=t[i:]; print('Delete an analysis' in s and '/167' in s, 'Delete an analysis from the library' in n, '/169' in n)"` | `True False True` |
| 8 | `grep -n 'Last updated' ROADMAP.md \| grep -c '2026-11'` | `1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
