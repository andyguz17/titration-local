# Validation 01 · Decision log rows in the Shell and Analysis briefs

Feature: `frame-scroll` · Epic: `01-decision-log` · Ticket: `01-brief-rows`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/frame-scroll`. No server.

Ready when: `git -C /home/andres/Helios/titration/.claude/worktrees/frame-scroll rev-parse --abbrev-ref HEAD` prints `feat/frame-scroll`.

## Preconditions

- None.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `awk '/## Decision log/{f=1} f' docs/design/modules/00-shell/brief.md \| grep '^|' \| tail -1 \| cut -c1-40` | Starts with `| 2026-11-05 | v16 |` |
| 2 | `awk '/## Decision log/{f=1} f' docs/design/modules/00-shell/brief.md \| grep '^|' \| tail -1 \| grep -c 'The frame owns the scroll.*The Conversation follows the newest text'` | `1` |
| 3 | `awk '/## Decision log/{f=1} f' docs/design/modules/00-shell/brief.md \| grep '^|' \| tail -1 \| grep -o '#114\|#37\|frame-scroll\|never moves the page\|previous/next\|stick' \| sort -u \| wc -l` | `6` |
| 4 | `awk '/## Decision log/{f=1} f' docs/design/modules/02-analysis/brief.md \| grep '^|' \| tail -1 \| cut -c1-40` | Starts with `| 2026-11-05 | v5 |` |
| 5 | `awk '/## Decision log/{f=1} f' docs/design/modules/02-analysis/brief.md \| grep '^|' \| tail -1 \| grep -o '#114\|#105\|#116\|100,000\|frame-scroll\|Fixed head in every view, virtualized tables\|3,917 rows\|Runs and History' \| sort -u \| wc -l` | `8` |
| 6 | `git diff --stat --relative -- docs/design/05-pending.md docs/design/03-artifacts.md docs/design/mockups \| wc -l` | `0` |
| 7 | `git diff --name-only \| sort` | Exactly two lines: `docs/design/modules/00-shell/brief.md` and `docs/design/modules/02-analysis/brief.md` |
| 8 | `grep -c 'follows the newest text' docs/design/modules/00-shell/brief.md` | `2` or more (the point 4 sentence and the Decision log row) |
| 9 | `grep -c 'rows in view' docs/design/modules/02-analysis/brief.md` | `2` or more (the output sentence and the Decision log row) |
| 10 | `grep -ci 'chat' docs/design/modules/00-shell/brief.md` | Same number as `git show HEAD:docs/design/modules/00-shell/brief.md \| grep -ci 'chat'` (no new "chat") |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
