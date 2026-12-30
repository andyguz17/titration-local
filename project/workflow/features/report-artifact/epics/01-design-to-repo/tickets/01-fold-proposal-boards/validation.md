# Validation 01 · Fold the proposal boards

Feature: `report-artifact` · Epic: `01-design-to-repo` · Ticket: `01-fold-proposal-boards`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/report-artifact.
```

Ready when: `ls docs/design/mockups/conversation-first/project/Report-Making.dc.html` prints the path.

## Preconditions

- None. Every command is read-only except step 7, which regenerates files in place.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` | Exit 0; the first line says `90 boards` and `order ok: True`; every board line ends `OK` |
| 2 | `cd docs/design/mockups/conversation-first/project && ls Report*.dc.html \| wc -l` and `ls Artifact-Used-In.dc.html Artifact-Used-In-Open.dc.html` and `ls Artifact-History.dc.html Library-Report.dc.html` | `12`; both Used in files are listed; the last command fails for both names (No such file) |
| 3 | `grep -rl d6c36f810a0a882071fb58e9dcc8847b docs/design/mockups/conversation-first \| wc -l` | `0` |
| 4 | `grep -c '\.cv-urow{\|\.cv-umenu{\|\.cv-upill \|\.cv-doc__srcs' docs/design/mockups/conversation-first/project/conversation-first.css` and `grep -l '\.cv-urow{' docs/design/mockups/conversation-first/project/*.dc.html \| wc -l` | the first is 4 or more; the second is `0` |
| 5 | In `docs/design/mockups/conversation-first/project/`: `grep -c 'Laboratory Stewardship: Q3 2026 Executive Briefing' Library.dc.html`, `grep -c 'Reports<span class="tn-segmented__count">1</span>' Library.dc.html`, `grep -c 'disabled>Reports' Library.dc.html` | `1`, `1`, `0` |
| 6 | In the same folder: `grep -c 'Version 1.0.0' Report.dc.html`; `grep -c 'cv-doc__srcs' Report.dc.html`; `grep -c 'source deleted' Report-Source-Deleted.dc.html`; `grep -c 'Used in <strong>2 reports' Artifact-Used-In.dc.html`; `grep -c 'Earlier version' Artifact-Used-In-Open.dc.html`; `grep -c 'Version 1.0.0 of 2' Report-Version-Earlier.dc.html` | each is `1` or more |
| 7 | From the repo root run `python3 -I docs/design/mockups/conversation-first/gen/patch_base.py && python3 -I docs/design/mockups/conversation-first/gen/build_all.py`, then `git status --porcelain docs/design/mockups/conversation-first \| md5sum` and `git diff docs/design/mockups/conversation-first \| md5sum`; run the two generator commands again and the two `md5sum` commands again | Every generator run exits 0; the two checksums after the second run equal the two after the first run |
| 8 | `git diff --stat origin/main -- docs/design/mockups/conversation-first/project/Report-Select.dc.html docs/design/mockups/conversation-first/project/Report-Comment.dc.html docs/design/mockups/conversation-first/project/Report-Review.dc.html docs/design/mockups/conversation-first/project/Report-Published.dc.html docs/design/mockups/conversation-first/project/Task-FromReport.dc.html docs/design/mockups/conversation-first/project/Artifact-Runs.dc.html` | Prints nothing |
| 9 | `python3 -I -c "import json;c=json.load(open('docs/design/mockups/conversation-first/project/canvas.json'));n=c['notes'];print(len(c['order']),'Artifact-History.dc.html' in c['boards']);[print(v['text'],sum(1 for b in c['boards'].values() if b['y']==v['y']+300)) for v in n.values()]"` | First line `90 False`; the lines for `Report`, `Analysis` and `Library` end `12`, `19` and `6` |
| 10 | `grep -c '2026-12-07' docs/design/modules/03-report/brief.md docs/design/modules/02-analysis/brief.md docs/design/modules/11-library/brief.md` | Each file prints 1 or more |
| 11 | `grep -c '^| R[0-9]* ' docs/design/modules/03-report/brief.md`, `grep -c '^| A[0-9]* ' docs/design/modules/02-analysis/brief.md`, `grep -c 'Artifact-History' docs/design/modules/02-analysis/brief.md docs/design/modules/03-report/brief.md` | `12`, `19`, and `0` for both files |
| 12 | `grep -n '^| 278 \|^| 235 ' docs/design/05-pending.md` and `grep -c '^| 28[89] \|^| 293 ' docs/design/05-pending.md` | Row 278 says closed and 2026-12-07 and mentions the line under the header; row 235 says the version a report reads is decided and still lists the newer-version notice as open; the count is `3` |
| 13 | `grep -c 'Version 64, 2026-12-07' docs/design/03-artifacts.md` and `grep -c '90 artboards' docs/design/03-artifacts.md` and `grep -c 'publishing this version to the canvas is owed' docs/design/03-artifacts.md` | `1` or more for each |
| 14 | `grep -c 'versions' docs/modules/03-report/README.md` and `grep -n 'List of\|list of' docs/modules/03-report/report-publish-and-export/brief.md` | README mentions versions in the `report-artifact` row; the publish brief's scope no longer lists "History on a report: its versions" (`grep -c 'History on a report: its versions' ` prints `0`) |
| 15 | `git diff --name-only origin/main \| grep -v '^docs/' \| wc -l` | `0` (every changed file is under `docs/`) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
