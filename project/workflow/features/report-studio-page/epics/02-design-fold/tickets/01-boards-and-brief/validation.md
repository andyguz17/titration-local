# Validation 01 · Boards and brief

Feature: `report-studio-page` · Epic: `02-design-fold` · Ticket: `01-boards-and-brief`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/report-studio-page.
```

Ready when: `ls docs/design/mockups/conversation-first/project/Report-Text-Bar.dc.html` prints the path.

## Preconditions

- None. Every command is read-only except step 7, which regenerates files in place. `P` stands for `docs/design/mockups/conversation-first/project`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` and the same piped to `grep -vc 'OK$'` | Exit 0; the first line says `151 boards` and `order ok: True`; the count of lines not ending `OK` is `5` |
| 2 | `ls P/Report-Text-Bar.dc.html P/Report-Text-Bar-Assistant.dc.html P/Report-Version-By-Hand.dc.html` and `ls P \| grep -c '^Text-'` | The three files are listed; the count is `0` |
| 3 | `grep -c 'Typed by you' P/Report-Text-Bar.dc.html`; `grep -o 'aria-label="\(Move up\|Move down\|Take out of the report\)"' P/Report-Text-Bar.dc.html \| sort -u \| wc -l`; `grep -c 'aria-label="Move up"[^>]*disabled\|disabled[^>]*aria-label="Move up"' P/Report-Text-Bar.dc.html`; `grep -c 'Written by the Assistant\|<span>From the analysis</span>' P/Report-Text-Bar.dc.html` | `1` or more; `3`; `1` or more; `0` |
| 4 | `grep -c 'Written by the Assistant' P/Report-Text-Bar-Assistant.dc.html`; `grep -c 'For decision' P/Report-Text-Bar-Assistant.dc.html`; `grep -o 'aria-label="\(Move up\|Move down\|Take out of the report\)"' P/Report-Text-Bar-Assistant.dc.html \| sort -u \| wc -l` | `1` or more; `1` or more; `3` |
| 5 | `grep -c 'Report studio' P/Report-Version-By-Hand.dc.html`; `grep -c 'Version 1.1.0' P/Report-Version-By-Hand.dc.html`; `grep -c 'Removed · Share by service' P/Report-Version-By-Hand.dc.html`; `grep -c 'px-blk is-on' P/Report-Version-By-Hand.dc.html` | `1` or more for the first three; `0` for the last |
| 6 | `grep -l 'pp-wrap{\|pp-cur{\|\.px-typed \.px-blk__tools{' P/*.dc.html \| wc -l` | `0` (no board carries the proposal's rules inline) |
| 7 | From the repo root run `python3 -I docs/design/mockups/conversation-first/gen/patch_base.py && python3 -I docs/design/mockups/conversation-first/gen/build_all.py`, then `git status --porcelain docs/design/mockups/conversation-first \| md5sum` and `git diff docs/design/mockups/conversation-first \| md5sum`; run the two generator commands again and the two `md5sum` commands again | Every generator run exits 0; the two checksums after the second run equal the two after the first run |
| 8 | `python3 -I -c "import json;c=json.load(open('docs/design/mockups/conversation-first/project/canvas.json'));b=c['boards'];n=[v for v in c['notes'].values() if v['text']=='Report'][0];print(len(c['order']),sum(1 for v in b.values() if v['y']==n['y']+300));[print(b[k]['title'][:3]) for k in ('Report-Text-Bar.dc.html','Report-Text-Bar-Assistant.dc.html','Report-Version-By-Hand.dc.html')]"` | First line `151 24`; then `R24`, `R25`, `R26` |
| 9 | `grep -c 'brief v7' docs/design/modules/03-report/brief.md`; `grep -c '^| 2026-12-15 | v7 ' docs/design/modules/03-report/brief.md`; `grep '^| 2026-12-15 | v7 ' docs/design/modules/03-report/brief.md | grep -c 'Removed ·'`, the same with `'Written by the Assistant'` and with `'Typed by you'`; `grep -c '^| R2[456] ' docs/design/modules/03-report/brief.md` | `1` or more; `1`; `1` for each of the three texts; `3` |
| 10 | `grep -c 'Report-Text-Bar.dc.html\|Report-Text-Bar-Assistant.dc.html\|Report-Version-By-Hand.dc.html' docs/modules/03-report/report-studio-page/brief.md`; `grep -c 'the bar is drawn only on a chart\|wording not drawn' docs/modules/03-report/report-studio-page/brief.md`; `grep -c 'Written by the Assistant' docs/modules/03-report/report-studio-page/brief.md`; `grep -c 'Removed ·' docs/modules/03-report/report-studio-page/brief.md` | `3` or more; `0`; `1` or more; `1` or more |
| 11 | `grep -c '^\| 34[0-3] ' docs/design/05-pending.md`; `grep '^\| 292 ' docs/design/05-pending.md`; `grep '^\| 343 ' docs/design/05-pending.md` | `4`; row 292 says the label of a version made by hand is decided and names R26; row 343 says Move up off on the first block is drawn and still lists touch as open |
| 12 | (Whether the registry still says publishing is owed is not checked: the orchestrator publishes after this ticket.) `grep -c '151 artboards' docs/design/03-artifacts.md`; `grep -c 'Version 80, 2026-12-15' docs/design/03-artifacts.md`; `grep -c 'R21–R26' docs/design/03-artifacts.md` | `1` or more for each |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
