# Validation 02 · Fold the proposal into the Analysis canvas, the brief and the design system

Feature: `code-editor-assist` · Epic: `01-design-fold` · Ticket: `02-fold-canvas-and-brief`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/code-editor-assist.
```

Ready when: the worktree folder exists and `python3 --version` prints 3.10 or later.

## Preconditions

- none

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `rm -rf /tmp/cea-an && python3 -I docs/design/mockups/analysis/build_analysis.py /tmp/cea-an && python3 -I docs/design/mockups/check_dc.py /tmp/cea-an` | every line of the artboard list ends with `OK`; no line says `FAIL` or `MISSING` |
| 2 | `for f in /tmp/cea-an/project/*.dc.html; do cmp -s "$f" "docs/design/mockups/analysis/$(basename "$f")" || echo DIFF $f; done` | prints nothing |
| 3 | `ls docs/design/mockups/analysis | grep -c "^Code-"` | 9 |
| 4 | `grep -L "Format</button>" $(grep -l "an-ce__bar" docs/design/mockups/analysis/*.dc.html)` | prints nothing |
| 5 | `grep -l "chart({\|block(&quot;\|block(\"" docs/design/mockups/analysis/*.dc.html` | prints nothing |
| 6 | `grep -c "sql-keyword: #0b5cad\|sql-string: #a8480a\|sql-keyword: #7cc9ff\|sql-string: #ffab85" docs/design/mockups/design-system/tokens.css` | 4 |
| 7 | `grep -c "2026-11-10" docs/design/modules/02-analysis/brief.md` and `grep -c "2026-11-10" docs/design/03-artifacts.md` | each 1 or more |
| 8 | `grep -c "^| 181 |.*| open |" docs/design/05-pending.md` | 1 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -rf /tmp/cea-an
```
