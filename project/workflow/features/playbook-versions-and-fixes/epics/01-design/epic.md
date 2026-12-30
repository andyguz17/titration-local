# Epic 01 · Design to the repo

Feature: `playbook-versions-and-fixes` · Status: see `state.json`

## Goal

The eleven boards decided with the product owner on 2026-12-09 (a published playbook changed again with its version selector, the selector open, the changes published, publishing by asking, a draft that says its versions, a playbook made here on Playbooks with Open in the studio, a report piece with its figure, a new playbook that explains itself with a path, Add pressed, dropping a file, a pasted screenshot) are in the repo's design: the artboard sources and their generator, the Playbooks and Conversation module briefs, the pending table, the feature briefs and the canvas registry as version 67. Every later epic builds against the repo's design folder, not against the proposal.

## Why this is one testable unit

It is verified by opening files and running commands: the artboard check ends clean on 106 boards, the generator run on a copy gives the committed boards again, and the briefs, the pending table and the registry carry the decisions. No server is involved.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-versions-and-fixes up
```

Open: `http://localhost:5774`.

## Scenarios

Everything is read in `/home/andres/Helios/titration/.claude/worktrees/playbook-versions-and-fixes/docs/`.

### S1 · The boards are folded

- Given: the folder `docs/design/mockups/conversation-first/project/`
- When: the person lists it and runs `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first`
- Then: the check says 106 boards and every line ends `OK`; `Studio-Changed`, `Studio-Version-Menu`, `Studio-Republished`, `Studio-Publish-Asking`, `Playbooks-Made-Here`, `Studio-Add`, `Attach-Drop` and `Attach-Paste` exist; no proposal file name (`Version-Menu`, `Republished`, `Empty-Journey`, `Drop-Column`, …) was added and `Main.dc.html` is still Start

### S2 · A published playbook on the boards

- Given: `Studio-Published`, `Studio-Changed`, `Studio-Version-Menu`, `Studio-Republished`, `Studio-Publish-Asking`
- When: the person opens them
- Then: each has the version selector under the header, saying which version is shown, `Installed` or `Not published`, and on the left `People get this version` or `People get version 1.0.0`; none has the Discard bin and none has an `Installed` tag in the header; `Studio-Changed` has `Publish changes`; no board says the conversation leaves the studio

### S3 · The replaced boards

- Given: `Studio`, `Studio-Report`, `Studio-Empty`
- When: the person opens them
- Then: `Studio` says `draft, not published · will be version 1.0.0` and its piece says `Analysis · version 2`; `Studio-Report` draws the table as a figure with `From the analysis`; `Studio-Empty` shows `How one is made`, the path of five stops and three numbered steps, and no `No pieces yet`

### S4 · The generator is the source

- Given: a clean tree after the ticket
- When: the person copies `docs/design/mockups/conversation-first` to a scratch folder, runs `gen/patch_base.py` then `gen/build_all.py` there and compares the two `project` folders
- Then: there is no difference; no board or stylesheet of the folder carries a `pp-` class

### S5 · The briefs say what was decided

- Given: `docs/design/modules/12-playbooks/brief.md`, `docs/design/modules/01-conversation/brief.md`, `docs/design/05-pending.md`, `docs/design/03-artifacts.md`
- When: the person reads the Decision logs, the artboards tables, rows 226 and 258 and the last two rows, and the registry row
- Then: the Playbooks brief is v4 with 27 artboards and no longer says the conversation leaves the studio outside its Decision log; the Conversation brief is v5 with 23 artboards and says files are dropped and screenshots pasted; row 226 is narrowed to going back after updating a playbook Helios ships, row 258 to zoom, search and download; two new rows end the table; the registry names version 67 with 106 artboards and says publishing it is owed

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-fold-boards` | M | none | Generator and stylesheet, eight new boards, four replaced, the published boards without the bin, two module briefs, pending rows, three feature briefs, registry |
