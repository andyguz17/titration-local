# Validation 03 · Briefs and registry

Feature: `conversation-order-and-scroll` · Epic: `01-design-folded` · Ticket: `03-briefs-and-registry`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
cd /home/andres/Helios/titration/.claude/worktrees/conversation-order-and-scroll
```

Ready when: the directory exists and `git status --short` runs.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "version 26, 31 artboards" docs/design/modules/02-analysis/brief.md` | `1` |
| 2 | `grep -c '^| A29 | `Question-Waiting`\|^| A30 | `Question-Answered`\|^| A31 | `Question-Answered-Running`' docs/design/modules/02-analysis/brief.md` | `3` |
| 3 | `grep -c "^| 2026-11-05 | v5 |" docs/design/modules/02-analysis/brief.md` | `1` |
| 4 | `grep -c "version 16" docs/design/modules/00-shell/brief.md` | at least `1` |
| 5 | `grep -c '^| S4m | `Assistant-Question`' docs/design/modules/00-shell/brief.md; grep -c "Stopped · not answered" docs/design/modules/00-shell/brief.md` | `1`, at least `1` |
| 6 | `grep -c "^| 2026-11-05 | v16 |" docs/design/modules/00-shell/brief.md` | `1` |
| 7 | `grep -c "Published v16 (2026-11-05\|Published v26 (2026-11-05" docs/design/03-artifacts.md` | `2` |
| 8 | `grep -c "Analysis · proposal 2026-11-05" docs/design/03-artifacts.md` | at least `1` |
| 9 | `git diff --name-only origin/main -- docs/design/modules docs/design/03-artifacts.md docs/design/05-pending.md` | Exactly `docs/design/03-artifacts.md`, `docs/design/modules/00-shell/brief.md`, `docs/design/modules/02-analysis/brief.md` |
| 10 | `git diff origin/main -- docs/design/modules/00-shell/brief.md docs/design/modules/02-analysis/brief.md \| grep "^+" \| grep -c -i "chat\b\|Answered:\|scroll"` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# nothing to remove
```
