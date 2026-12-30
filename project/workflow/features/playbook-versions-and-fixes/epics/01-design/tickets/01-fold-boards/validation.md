# Validation 01 · Fold the boards into the repo

Feature: `playbook-versions-and-fixes` · Epic: `01-design` · Ticket: `01-fold-boards`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
No server is needed. Run in /home/andres/Helios/titration/.claude/worktrees/playbook-versions-and-fixes.
```

Ready when: `ls docs/design/mockups/conversation-first/project/Studio-Changed.dc.html` prints the path.

## Preconditions

- None. Every command reads the repo; step 9 writes only inside a scratch folder it makes with `mktemp -d`.
- Type once per shell: `P=docs/design/mockups/conversation-first/project; D=docs/design; PUBLISHED="Studio-Published Studio-Changed Studio-Version-Menu Studio-Republished Studio-Publish-Asking"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first; echo exit=$?` | The first line says `106 boards` and `order ok: True`; every board line ends `OK`; `exit=0` |
| 2 | `for b in Studio-Changed Studio-Version-Menu Studio-Republished Studio-Publish-Asking Playbooks-Made-Here Studio-Add Attach-Drop Attach-Paste; do test -f $P/$b.dc.html && echo ok $b; done` | Eight lines, each `ok` with its name |
| 3 | `ls $P/Version-Menu.dc.html $P/Republished.dc.html $P/Publish-Asking.dc.html $P/Draft-Versions.dc.html $P/Playbooks-Open.dc.html $P/Report-Figure.dc.html $P/Empty-Journey.dc.html $P/Drop-Column.dc.html $P/Paste-Image.dc.html $P/Add-Pressed.dc.html 2>&1 \| grep -c 'No such file'`; `git diff --stat origin/main -- $P/Main.dc.html \| wc -l` | `10`, then `0` |
| 4 | `grep -rlE '(^\|[^a-z])pp-' docs/design/mockups/conversation-first \| wc -l`; `grep -rl a4661b092cfe33e06afb1efa000979d6 docs/design/mockups/conversation-first \| wc -l`; `grep -c 'cv-journey' $P/conversation-first.css`; `grep -c 'cv-dropcol' $P/conversation-first.css`; `grep -c 'cv-changed' $P/conversation-first.css`; `grep -c 'keyframes' $P/Studio-Empty.dc.html` | `0`, `0`, three numbers of `1` or more, `0` |
| 5 | `for b in $PUBLISHED; do printf '%s %s %s %s\n' $b $(grep -c 'Discard this playbook' $P/$b.dc.html) $(grep -c 'cv-vpill' $P/$b.dc.html) $(grep -c 'People get' $P/$b.dc.html); done` | Five lines; in each the first number is `0` and the other two are `1` or more |
| 6 | `grep -c 'Publish changes' $P/Studio-Changed.dc.html`; `grep -c 'People get version 1.0.0' $P/Studio-Changed.dc.html`; `grep -c 'Not published' $P/Studio-Changed.dc.html`; `grep -c 'cv-vmenu' $P/Studio-Version-Menu.dc.html`; `grep -c 'People get this version' $P/Studio-Republished.dc.html`; `grep -c '<p>Publish it</p>' $P/Studio-Publish-Asking.dc.html`; `grep -c 'Version 1.0.0' $P/Studio-Published.dc.html`; `grep -c 'First published' $P/Studio-Published.dc.html` | Each is `1` or more |
| 7 | `grep -c 'will be version 1.0.0' $P/Studio.dc.html`; `grep -c 'Analysis · version 2' $P/Studio.dc.html`; `grep -c 'Version 2 · preview with Northgate Health data' $P/Studio.dc.html`; `grep -L 'will be version 1.0.0' $(grep -l 'Playbook · draft, not published' $P/*.dc.html) \| wc -l` | Three numbers of `1` or more, then `0` |
| 8 | `grep -c 'From the analysis' $P/Studio-Report.dc.html`; `grep -c 'How one is made' $P/Studio-Empty.dc.html`; `grep -c 'No pieces yet' $P/Studio-Empty.dc.html`; `grep -c 'Open in the studio' $P/Playbooks-Made-Here.dc.html`; `grep -c 'cv-file--add is-on' $P/Studio-Add.dc.html`; `grep -c 'Drop files here' $P/Attach-Drop.dc.html`; `grep -c 'to add them to this conversation' $P/Attach-Drop.dc.html`; `grep -c 'Pasted image 14.32.png' $P/Attach-Paste.dc.html` | `1` or more, `1` or more, `0`, then five numbers of `1` or more |
| 9 | `S=$(mktemp -d); cp -r docs/design/mockups/conversation-first $S/cf; python3 -I $S/cf/gen/patch_base.py && python3 -I $S/cf/gen/build_all.py; echo gen=$?; diff -r $S/cf/project $P && echo SAME; python3 -I $S/cf/gen/patch_base.py && python3 -I $S/cf/gen/build_all.py; diff -r $S/cf/project $P && echo SAME-AGAIN; rm -r $S` | `gen=0`, then `SAME` with no difference printed, then `SAME-AGAIN` |
| 10 | `git diff --name-only origin/main -- $P \| grep -v -E '/(Studio\|Playbooks)[^/]*\.dc\.html$\|/Attach-(Drop\|Paste)\.dc\.html$\|/canvas\.json$\|/conversation-first\.css$' \| wc -l` | `0` |
| 11 | `python3 -I -c "import json,re,collections;c=json.load(open('$P/canvas.json'));print(len(c['order']),c['pages']);print(sorted(collections.Counter(re.match('[A-Z]+',b['title']).group(0) for b in c['boards'].values()).items()));[print(c['boards'][f+'.dc.html']['title'].split()[0],c['boards'][f+'.dc.html']['h']) for f in ['Studio','Studio-Report','Studio-Published','Studio-Empty','Studio-Changed','Studio-Version-Menu','Studio-Republished','Studio-Publish-Asking','Playbooks-Made-Here','Studio-Add','Attach-Drop','Attach-Paste']]"; grep -c 'leaves the studio' $P/canvas.json` | `106 []`; `[('A', 20), ('C', 23), ('L', 6), ('P', 27), ('R', 12), ('S', 14), ('T', 4)]`; twelve lines `P4 1000`, `P5 1240`, `P16 1100`, `P20 1080`, `P22 1000`, `P23 1000`, `P24 1000`, `P25 1000`, `P26 900`, `P27 1000`, `C22 900`, `C23 900`; then `0` |
| 12 | `B=$D/modules/12-playbooks/brief.md; grep -c '^\| 20[0-9-]* \| v4 ' $B; grep -c '^\| P[0-9]* ' $B; for b in Studio-Changed Studio-Version-Menu Studio-Republished Studio-Publish-Asking Playbooks-Made-Here Studio-Add; do grep -c "$b" $B; done; grep -v '^\| 20' $B \| grep -c 'leaves the studio'; grep -c 'version 67' $B; grep -c '27 artboards' $B` | `1`; `27`; six numbers of `1` or more; `0`; `1` or more; `1` or more |
| 13 | `grep -n '^\| 20[0-9-]* \| v4 ' $D/modules/12-playbooks/brief.md` and read the row | It says, in plain words, all of: the conversation stays the studio after Publish (replacing decision 8 of v3); a change makes the next version, not published; the selector under the header; going back by publishing an earlier version; one version published at a time; the Assistant publishes when asked; 1.0.0 then the minor number; publishing moves the installation; saved work stays its own copy; a person's changed copy is used when opened from the Library; the new playbook's path; the Add button |
| 14 | `C=$D/modules/01-conversation/brief.md; grep -c '^\| 20[0-9-]* \| v5 ' $C; grep -c '^\| C[0-9]* ' $C; grep -c 'Attach-Drop' $C; grep -c 'Attach-Paste' $C; grep -c 'Pasted image' $C; grep -c 'version 67' $C; grep -c '23 artboards' $C` | `1`; `23`; then five numbers of `1` or more |
| 15 | `grep '^\| 226 \|^\| 258 ' $D/05-pending.md` and read the two rows; `tail -2 $D/05-pending.md \| cut -c1-400` | Row 226 says editing a published playbook and going back are decided and names what stays open (going back after updating a playbook Helios ships); row 258 says dropping and pasting are decided and zoom, search and download stay open; the last two rows are about the selector while a publish runs or fails, and about a playbook Helios ships having no Open in the studio |
| 16 | `grep -c 'Version 67, ' $D/03-artifacts.md`; `grep -c '106 artboards' $D/03-artifacts.md`; `grep -c 'C1–C23' $D/03-artifacts.md`; `grep -c 'P1–P27' $D/03-artifacts.md`; `grep -c 'publishing this version to the canvas is owed' $D/03-artifacts.md`; `grep -c '98 artboards' $D/03-artifacts.md` | Five numbers of `1` or more, then `0` |
| 17 | `M=docs/modules; grep -c 'leaves the studio' $M/12-playbooks/playbook-studio/brief.md; grep -ci 'editing a published playbook (pending row 226)\|editing a published playbook (row 226)\|not drawn, pending row 226' $M/12-playbooks/playbook-studio/brief.md $M/12-playbooks/playbook-update/brief.md; grep -ci 'dropping or pasting a file: pending row 258\|dropping or pasting a file)' $M/01-conversation/conversation-documents/brief.md` | `0`; two lines ending `:0`; `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only.

```sh
nothing
```
