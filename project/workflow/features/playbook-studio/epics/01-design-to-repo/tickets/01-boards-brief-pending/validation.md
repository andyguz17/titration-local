# Validation 01 · Boards, brief and registry

Feature: `playbook-studio` · Epic: `01-design-to-repo` · Ticket: `01-boards-brief-pending`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/playbook-studio.
```

Ready when: `ls docs/design/mockups/conversation-first/project/Studio-Publish-Off.dc.html` prints the path.

## Preconditions

- None. Every command reads the repo; step 8 writes only inside a scratch folder it makes with `mktemp -d`.
- `P` below stands for `docs/design/mockups/conversation-first/project`. Type `P=docs/design/mockups/conversation-first/project` once per shell.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first; echo exit=$?` | The first line says `98 boards` and `order ok: True`; every board line ends `OK`; `exit=0` |
| 2 | `for b in Studio-Publish-Off Studio-Published Studio-Publish-Failed Studio-Piece-Broken Playbooks-Draft Studio-Empty Studio-Discard; do test -f $P/$b.dc.html && echo ok $b; done` | Seven lines, each `ok` with its name |
| 3 | `ls $P/About-Ready.dc.html $P/Discard.dc.html $P/Discard-Confirm.dc.html $P/Source-Download.dc.html $P/Published.dc.html $P/Publish-Failed.dc.html $P/Piece-Broken.dc.html 2>&1 \| grep -c 'No such file'` | `7` |
| 4 | `grep -rl 'Everyone on Titration' docs/design/mockups/conversation-first \| wc -l`; `grep -rl a329fba1ba72ff60fe5a24f6fff053cf docs/design/mockups/conversation-first \| wc -l`; `grep -li 'template' $P/Studio*.dc.html $P/Playbooks*.dc.html \| wc -l` | `0`, `0`, `0` |
| 5 | `for b in Studio Studio-Report Studio-Guide Studio-Guide-Answered Studio-Source Studio-About Studio-Publish-Off Studio-Publish-Failed Studio-Piece-Broken Studio-Empty Studio-Discard; do printf '%s %s %s\n' $b $(grep -c 'aria-label="Discard this playbook"' $P/$b.dc.html) $(grep -c 'title="Comes with Try it"' $P/$b.dc.html); done`; then `grep -c 'aria-label="Discard this playbook"' $P/Studio-Published.dc.html` | Eleven lines, each with two numbers of `1` or more; then `0` |
| 6 | `grep -c 'A playbook made here is for this Organization.' $P/Studio-About.dc.html`; `grep -c 'Only Northgate Health' $P/Studio-About.dc.html`; `grep -c 'Download' $P/Studio-Source.dc.html`; `grep -c 'Discard this playbook?' $P/Studio-Discard.dc.html`; `grep -c 'The Guide and the working notes are deleted. The analyses and reports stay in this conversation.' $P/Studio-Discard.dc.html` | `1` or more, `0`, `1` or more, `1` or more, `1` or more |
| 7 | `grep -c 'Publish is off: 1 question for you is still open in the Guide' $P/Studio-Publish-Off.dc.html`; `grep -c 'Published for Northgate Health and installed · version 1.0.0' $P/Studio-Published.dc.html`; `grep -c 'Could not publish' $P/Studio-Publish-Failed.dc.html`; `grep -c 'This analysis no longer runs' $P/Studio-Piece-Broken.dc.html`; `grep -c 'No pieces yet' $P/Studio-Empty.dc.html`; `grep -c 'Draft, not published' $P/Playbooks-Draft.dc.html`; `grep -c 'Not published yet' $P/Playbooks-Draft.dc.html` | Each is `1` or more |
| 8 | `S=$(mktemp -d); cp -r docs/design/mockups/conversation-first $S/cf; python3 -I $S/cf/gen/patch_base.py && python3 -I $S/cf/gen/build_all.py; echo gen=$?; diff -r $S/cf/project $P && echo SAME; python3 -I $S/cf/gen/patch_base.py && python3 -I $S/cf/gen/build_all.py; diff -r $S/cf/project $P && echo SAME-AGAIN; rm -r $S` | `gen=0`, then `SAME` with no difference printed, then `SAME-AGAIN` |
| 9 | `for b in $P/Playbooks*.dc.html; do printf '%s %s %s\n' $(basename $b) $(grep -c 'disabled>.*New playbook' $b) $(grep -c '>Drafts<span class="tn-segmented__count">' $b); done` | Eight lines (`Playbooks`, `-Draft`, `-Empty`, `-Install-Failed`, `-Installed`, `-Installing`, `-Unchecked`, `-Update`), each ending `0 1` |
| 10 | `git diff --stat origin/main -- $P/Studio-Try.dc.html $P/Main.dc.html $P/Report.dc.html $P/Library.dc.html $P/Artifact-NoPlaybook.dc.html $P/Conversations.dc.html $P/Tasks.dc.html` | Prints nothing |
| 11 | `python3 -I -c "import json;c=json.load(open('docs/design/mockups/conversation-first/project/canvas.json'));n=c['notes'];print(len(c['order']),c['pages']);[print(v['text'],sum(1 for b in c['boards'].values() if b['y']==v['y']+300)) for v in n.values()]"` | First line `98 []`; the line for `Playbooks` ends `21`; the lines for `Shell`, `Conversation`, `Analysis`, `Report`, `Tasks`, `Library` end `14`, `21`, `20`, `12`, `4`, `6` |
| 12 | `python3 -I -c "import json;c=json.load(open('docs/design/mockups/conversation-first/project/canvas.json'));[print(c['boards'][f+'.dc.html']['title'][:4], c['boards'][f+'.dc.html']['h']) for f in ['Studio-Publish-Off','Studio-Published','Studio-Publish-Failed','Studio-Piece-Broken','Playbooks-Draft','Studio-Empty','Studio-Discard']]"` | Seven lines: `P15 ` 1180, `P16 ` 1100, `P17 ` 1180, `P18 ` 1080, `P19 ` 900, `P20 ` 1000, `P21 ` 1100 |
| 13 | `B=docs/design/modules/12-playbooks/brief.md; grep -c '^| 2026-12-09 | v3 ' $B; grep -c '^| P[0-9]* ' $B; for b in Studio-Publish-Off Studio-Published Studio-Publish-Failed Studio-Piece-Broken Playbooks-Draft Studio-Empty Studio-Discard; do grep -c "$b" $B; done; grep -v '^| 20' $B \| grep -ci 'everyone on Titration'; grep -c 'version 66' $B` | `1`; `21`; seven numbers of `1` or more; `0`; `1` or more |
| 14 | `grep -n '^| 2026-12-09 | v3 ' docs/design/modules/12-playbooks/brief.md` and read the row | It mentions, in plain words, all of: this Organization only; drafts on the Playbooks page with Continue; Download; no Publish with a question open; New playbook; removing a piece by asking; Save as playbook in the same conversation; published and installed in one step; Discard with the bin |
| 15 | `F=docs/modules/12-playbooks/playbook-studio/brief.md; grep -ci 'for everyone on Titration' $F; grep -c 'Studio-Empty' $F; grep -c 'Studio-Publish-Failed' $F; grep -c 'Studio-Piece-Broken' $F; grep -c '297' $F` | `0`, then four numbers of `1` or more |
| 16 | `grep -c 'Version 66, 2026-12-09' docs/design/03-artifacts.md`; `grep -c '98 artboards' docs/design/03-artifacts.md`; `grep -c 'P1–P21' docs/design/03-artifacts.md`; `grep -c 'publishing this version to the canvas is owed' docs/design/03-artifacts.md`; `grep -c '91 artboards' docs/design/03-artifacts.md` | `1` or more for the first four; the last is `0` (or the count appears only inside the Version 65 line, which is then reported as observed) |
| 17 | `grep -c '^| 295 \|^| 296 \|^| 297 ' docs/design/05-pending.md` | `3` |
| 18 | `git diff --name-only origin/main -- docs/design docs/modules/12-playbooks \| grep -c 'mockups/conversation-first/project/.*\.dc\.html'`; `git diff --name-only origin/main -- docs/design/mockups \| grep -v 'conversation-first/' \| wc -l` | The first is `20` or more (7 new, 13 corrected); the second is `0` (no other canvas folder changed) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
