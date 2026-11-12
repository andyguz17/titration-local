# Validation 01 · Analysis canvas sources

Feature: `analysis-ui-polish` · Epic: `01-design-folded` · Ticket: `01-analysis-canvas-sources`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-ui-polish`. No server is needed.

```sh
rm -rf /tmp/an-polish
python3 -I docs/design/mockups/analysis/build_analysis.py /tmp/an-polish
```

Ready when: the command prints a line starting with `written [`.

## Preconditions

- `git show origin/main:docs/design/mockups/analysis/canvas.json | grep -c '"expand"'` printed a number N before the steps (the board count on `main`).

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I docs/design/mockups/check_dc.py /tmp/an-polish` | Exit 0; the first line says `N+3 boards; order ok: True`; every artboard line ends in `OK` |
| 2 | `diff -r /tmp/an-polish/project docs/design/mockups/analysis -x build_analysis.py -x __pycache__` | No output, exit 0 |
| 3 | `sed -n '/aria-label="Remove from document"/,$p' docs/design/mockups/analysis/Workbook-Editor.dc.html \| grep -o 'aria-label="Remove from document"\|Ask to add\|Code</button>\|Run block</button>\|aria-label="Block actions"\|<h2 class="an-detail__t"' \| head -6 \| tr '\n' ' '` | `aria-label="Remove from document" Ask to add Code</button> Run block</button> aria-label="Block actions" <h2 class="an-detail__t"` |
| 4 | `grep -o 'Unsaved changes\|<h2 class="an-detail__t"' docs/design/mockups/analysis/Workbook-Manual.dc.html \| head -2 \| tr '\n' ' '` | `Unsaved changes <h2 class="an-detail__t"` |
| 5 | `grep -c 'Clinical draft · changes requested' docs/design/mockups/analysis/Workbook-Editor-Actions.dc.html; grep -c 'Unsaved changes' docs/design/mockups/analysis/Workbook-Editor-Actions.dc.html; grep -c 'Add block after' docs/design/mockups/analysis/Workbook-Editor-Actions.dc.html; grep -c 'Move up' docs/design/mockups/analysis/Workbook-Editor-Actions.dc.html; grep -c 'Move down' docs/design/mockups/analysis/Workbook-Editor-Actions.dc.html; grep -c 'Delete block' docs/design/mockups/analysis/Workbook-Editor-Actions.dc.html; grep -c 'Run block' docs/design/mockups/analysis/Workbook-Editor-Actions.dc.html` | Six numbers of 1 or more, then `0` |
| 6 | `grep -c '>Restore version 1.3.0?<' docs/design/mockups/analysis/History-Restore.dc.html; grep -c 'Unsaved changes on this page will be lost.' docs/design/mockups/analysis/History-Restore.dc.html; grep -c '>Open read-only<' docs/design/mockups/analysis/History-Restore.dc.html; grep -c 'Autosaved' docs/design/mockups/analysis/History.dc.html; grep -c '2 blocks changed' docs/design/mockups/analysis/History.dc.html` | `1`, `1`, `0`, `0`, `1` or more |
| 7 | `grep -c '>Deprecate this analysis?<' docs/design/mockups/analysis/Publish-Deprecate.dc.html; grep -c 'Scheduled runs stop and every view shows the notice.' docs/design/mockups/analysis/Publish-Deprecate.dc.html` | `1`, `1` |
| 8 | `grep -c 'viewBox="0 0 1000 200" width="1000" height="200"' docs/design/mockups/analysis/Workbook-Document.dc.html; grep -c 'viewBox="0 0 900 200" width="900" height="200"' docs/design/mockups/analysis/Workbook-Editor.dc.html; grep -c 'viewBox="0 0 640 200"' docs/design/mockups/analysis/Workbook-Proposal.dc.html` | Three numbers of 1 or more |
| 9 | `grep -rl 'pp-' /tmp/an-polish/project \| wc -l` | `0` |
| 10 | `git diff --name-only origin/main \| grep -v '^docs/design/mockups/analysis/' \| wc -l` | `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
rm -rf /tmp/an-polish
```
