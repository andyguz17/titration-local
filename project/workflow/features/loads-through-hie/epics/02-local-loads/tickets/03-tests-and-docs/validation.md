# Validation 03 · Nothing else loads HFS directly

Feature: `loads-through-hie` · Epic: `02-local-loads` · Ticket: `03-tests-and-docs`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/loads-through-hie.
```

Ready when: the folder exists.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -rnE 'fhir-load load[^\n]*(--url\|--organization)' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/README.md /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/AGENTS.md /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/packages /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/services /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/apps /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/apphost /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/docs/testing/MANUAL_TESTING_MATRIX.md --include=*.md \| wc -l` | `0` |
| 2 | `grep -n 'fhir-load load' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/docs/testing/MANUAL_TESTING_MATRIX.md` | At least one line, and none of them holds `--url` |
| 3 | `grep -nE '\$HFS[^a-zA-Z_].*(-X POST\|--data\|-d )\|bulk-submit' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/docs/testing/MANUAL_TESTING_MATRIX.md \| wc -l` | `0` |
| 4 | `grep -n -i 'under Aspire' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/packages/fhir-load/README.md /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/packages/README.md \| wc -l` | `0` |
| 5 | `grep -c 'fhir-load' /home/andres/Helios/titration/.claude/worktrees/loads-through-hie/.github/workflows/ci.yml` | A number above 0 |
| 6 | `pnpm --filter @titration/fhir-load check && pnpm --filter @titration/fhir-load test` | Both end green (exit code 0) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
