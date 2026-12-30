# Epic 02 · Design fold

Feature: `report-studio-page` · Status: see `state.json`

## Goal

The three decisions of the briefing of 2026-12-15 are in the repo's design: the bar on a text (the person's and the Assistant's), the label the version button shows for a change made by hand ("Removed · Share by service"), and Move up shown off on the first block. They are drawn as boards of the canvas "Titration · conversation first", written into the Report module brief with a Decision log row, into the feature brief, the pending file and the canvas registry. Every later epic builds against the repo's design folder, not against the proposal.

## Why this is one testable unit

It is verified by opening files and running two commands: the artboard check ends clean with three more boards, the generator run twice leaves no change, and the briefs, the pending rows and the registry carry the decisions. No server is involved.

## Start

No server is needed. Run in `/home/andres/Helios/titration/.claude/worktrees/report-studio-page`: `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` and, for the generator, `python3 -I docs/design/mockups/conversation-first/gen/patch_base.py` then `python3 -I docs/design/mockups/conversation-first/gen/build_all.py`.

Open: `docs/design/mockups/conversation-first/project/`. Ready when: the folder lists `Report-Text-Bar.dc.html`, `Report-Text-Bar-Assistant.dc.html` and `Report-Version-By-Hand.dc.html`.

## Scenarios

### S1 · The boards are in the sources

- Given: the project folder above
- When: the person lists it and runs the check
- Then: the check says `151 boards` and `order ok: True`; the three new files exist; `Report-Text-Bar-Assistant.dc.html` holds the text `Written by the Assistant`; `Report-Version-By-Hand.dc.html` holds `Removed · Share by service`; no file named `Text-A-*`, `Text-B-*` or `Text-C-*` exists

### S2 · The generator is the source

- Given: a clean tree after the ticket
- When: the person runs the two generator commands twice
- Then: `git status --porcelain docs/design/mockups/conversation-first` is the same after the second run as after the first

### S3 · The brief says what was decided

- Given: `docs/design/modules/03-report/brief.md`
- When: the person reads its Decision log and its Artboards table
- Then: there is a row dated 2026-12-15 with version v7 that carries the three decisions (the version label made of an action and the block's title; the bar on a text; the Assistant's text edited by hand becomes "Typed by you"), and the table lists R24, R25 and R26

### S4 · The loose ends are written down

- Given: `docs/design/05-pending.md`, `docs/design/03-artifacts.md` and `docs/modules/03-report/report-studio-page/brief.md`
- When: the person looks up rows 292 and 343, the line "Titration · conversation first" and the feature brief's Design gaps
- Then: row 292 says the label of a version made by hand is decided; row 343 says Move up off on the first block is drawn; the registry line says 151 artboards and that publishing this version is owed; the feature brief's Design gaps no longer list the bar on a text nor the sentence of a version made by hand

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-boards-and-brief` | S | none | Three boards in the generator, the module brief v7 with its Decision log row, the feature brief, pending rows, the registry line |
