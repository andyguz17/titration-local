# Validation 01 · Brief v10 and the artboards for deleting an analysis

Feature: `analysis-delete` · Epic: `01-design` · Ticket: `01-brief-and-artboards`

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
| 1 | `for n in Menu Published Box Run Used-By; do test -f docs/design/mockups/analysis/Library-Delete-$n.dc.html && echo ok; done \| wc -l` | `5` |
| 2 | `python3 -c "import json; c=json.load(open('docs/design/mockups/analysis/canvas.json',encoding='utf-8')); print(len(c['boards']), c['pages'], sum(k.startswith('Library-Delete-') for k in c['boards']))"` | `39 [] 5` |
| 3 | `R=$(mktemp -d) && python3 -I docs/design/mockups/analysis/build_analysis.py "$R" >/dev/null && python3 -I docs/design/mockups/check_dc.py "$R" \| grep -c ' OK$' && for f in "$R"/project/*.dc.html; do cmp -s "$f" "docs/design/mockups/analysis/$(basename "$f")" \|\| echo "DIFF $(basename "$f")"; done` | `39` and no `DIFF` line |
| 4 | `python3 -c "h=open('docs/design/mockups/analysis/Library-Delete-Published.dc.html',encoding='utf-8').read(); print('Deprecate it first.' in h, 'aria-disabled=\"true\"' in h)"` | `True True` |
| 5 | `python3 -c "h=open('docs/design/mockups/analysis/Library-Delete-Box.dc.html',encoding='utf-8').read(); print('Delete “ED Prolonged TAT Orders”?' in h, '1 version, 6 runs and 2 documents are deleted with it. This cannot be undone.' in h)"` | `True True` |
| 6 | `python3 -c "h=open('docs/design/mockups/analysis/Library-Delete-Run.dc.html',encoding='utf-8').read(); print('A run is in progress. Try again when it finishes.' in h)"` | `True` |
| 7 | `python3 -c "h=open('docs/design/mockups/analysis/Library-Delete-Used-By.dc.html',encoding='utf-8').read(); print('Used by' in h, 'They will say that their source was deleted.' in h, 'Executive Briefing' in h)"` | `True True True` |
| 8 | `grep -l 'Validated' docs/design/mockups/analysis/Main.dc.html docs/design/mockups/analysis/Main-Answer.dc.html docs/design/mockups/analysis/Library-Delete-*.dc.html \| wc -l` | `0` |
| 9 | `grep -c 'Actions for ' docs/design/mockups/analysis/Main.dc.html` | A number of 1 or more |
| 10 | `grep -c 'pp-' docs/design/mockups/analysis/Library-Delete-Box.dc.html` | `0` |
| 11 | `grep -n '^| 2026-11-10 | v10 |' docs/design/modules/02-analysis/brief.md \| grep -c '#167.*#169\|#169.*#167'` | `1` |
| 12 | `grep -c 'Library-Delete-' docs/design/modules/02-analysis/brief.md` | `5` or more |
| 13 | `grep -c 'delete_analysis' docs/design/modules/02-analysis/brief.md` | `1` or more |
| 14 | `grep 'Titration Analysis' docs/design/03-artifacts.md \| grep -c 'v28.*39 artboards\|39 artboards.*v28'` | `1` |
| 15 | `grep -c '^2026-11-10: Analysis brief v10' docs/design/05-pending.md` | `1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
