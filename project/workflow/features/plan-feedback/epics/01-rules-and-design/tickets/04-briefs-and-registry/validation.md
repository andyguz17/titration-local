# Validation 04 · Briefs and registry

Feature: `plan-feedback` · Epic: `01-rules-and-design` · Ticket: `04-briefs-and-registry`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
cd /home/andres/Helios/titration/.claude/worktrees/plan-feedback
```

Ready when: `git branch --show-current` prints `feat/plan-feedback`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -n "^Design:" docs/design/modules/02-analysis/brief.md docs/design/modules/00-shell/brief.md` | Analysis line contains `version 25`; Shell line contains `version 15` |
| 2 | `grep -c "Published v25" docs/design/03-artifacts.md; grep -c "Published v15" docs/design/03-artifacts.md` | `1` and `1` |
| 3 | `grep -n "^| 115 \|^| 123 \|^| 124 " docs/design/05-pending.md` | Three lines, each containing `done 2026-11-03` |
| 4 | `grep -n "2026-11-03" docs/design/modules/02-analysis/brief.md docs/design/modules/00-shell/brief.md` | At least one Decision log row in each file |
| 5 | `grep -n "^| A4 \|^| A13 \|^| A2[5-8] " docs/design/modules/02-analysis/brief.md` | Six rows; none contains `chat`, `Pause` or `Edit plan` |
| 6 | `grep -n "^| S4l " docs/design/modules/00-shell/brief.md` | One row naming `Assistant-Trace` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
