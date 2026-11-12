# Validation 02 · Brief, pending rows and registry

Feature: `analysis-ui-polish` · Epic: `01-design-folded` · Ticket: `02-briefs-and-registry`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`. No server is needed.

Ready when: `git status --short` lists only files under `docs/design/`.

## Preconditions

- Ticket 01 of this epic is done (the three new artboards exist in `docs/design/mockups/analysis/`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `grep -c "Workbook-Editor-Actions\|History-Restore\|Publish-Deprecate" docs/design/modules/02-analysis/brief.md` | `3` or more |
| 2 | `grep -o "version [0-9]*, [0-9]* artboards" docs/design/modules/02-analysis/brief.md \| head -1` | `version V, C artboards` where V and C are numbers; note them |
| 3 | `grep -o '"expand"' docs/design/mockups/analysis/canvas.json \| wc -l` | Equals C from step 2 |
| 4 | `grep -c "Published v$V (2026-11-05" docs/design/03-artifacts.md` with V from step 2 | `1` |
| 5 | `grep "^| 2026-11-05 " docs/design/modules/02-analysis/brief.md \| grep -c "Block head, confirmation boxes and chart scale.*#41.*#53.*Ask to add"` | `1` |
| 6 | `grep "^| 16 " docs/design/05-pending.md \| grep -c "in progress (2026-11-05.*block error state"` | `1` |
| 7 | `grep "^| 109 " docs/design/05-pending.md \| grep -c "fixed 2026-11-05"; grep "^| 109 " docs/design/05-pending.md \| grep -c 'still reads "Autosaved'` | `1`, then `0` |
| 8 | `tail -n 8 docs/design/05-pending.md \| grep -c "2026-11-05: analysis-ui-polish"; tail -n 8 docs/design/03-artifacts.md \| grep -c "analysis-ui-polish"` | `1`, `1` |
| 9 | `git diff --name-only origin/main \| grep -v '^docs/design/' \| wc -l` | `0` |
| 10 | `grep -n -i "\bchat\b\|\bcommit\b" docs/design/modules/02-analysis/brief.md \| grep "2026-11-05" \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

None.
