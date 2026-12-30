# Epic 01 · Design to the repo

Feature: `report-artifact` · Status: see `state.json`

## Goal

The proposal confirmed with the product owner on 2026-12-07 (a report with its own versions on the line under the header, every number a link, a Source view, the working and failure states, a report row in the Library, and "Used in" on an analysis) is in the repo's design: the artboard sources and their generator, the module briefs, the feature briefs, the pending file and the canvas registry. Every later epic builds against the repo's design folder, not against the proposal.

## Why this is one testable unit

It is verified by opening files and running two commands: the artboard check ends clean on 90 boards, the generator run twice leaves no change, and the briefs, the pending rows and the registry carry the decisions. No server is involved.

## Start

No server. Run in `/home/andres/Helios/titration/.claude/worktrees/report-artifact`: `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` and, for the generator, `python3 -I docs/design/mockups/conversation-first/gen/patch_base.py` then `python3 -I docs/design/mockups/conversation-first/gen/build_all.py`.

Open: `docs/design/mockups/conversation-first/project/`. Ready when: the folder lists `Report-Making.dc.html` and `Artifact-Used-In.dc.html` and does not list `Artifact-History.dc.html` or `Library-Report.dc.html`.

## Scenarios

### S1 · The sources are folded

- Given: the project folder above
- When: the person lists it and runs the check
- Then: the check says 90 boards and every line ends `OK`; twelve Report boards, `Artifact-Used-In` and `Artifact-Used-In-Open` exist, `Artifact-History` does not, and no file carries the proposal's logo path

### S2 · The generator is the source

- Given: a clean tree after the ticket
- When: the person runs the two generator commands twice
- Then: `git status` shows no new change under `docs/design/mockups/conversation-first/project/` after the second run

### S3 · The briefs say what was decided

- Given: the three module briefs
- When: the person reads the Decision log of Report, Analysis and Library
- Then: each has a row dated 2026-12-07 with the version number one higher than before, and the artboards tables list the new boards (Report R6 to R12, Analysis A18 and A19, no History board)

### S4 · The loose ends are written down

- Given: `docs/design/05-pending.md` and `docs/design/03-artifacts.md`
- When: the person looks up rows 278 and 235 and the "Titration · conversation first" line
- Then: row 278 is closed, row 235 says the pinned version is decided and the newer-version notice stays open, and the registry line names version 64 with 90 artboards and says publishing it is owed

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-fold-proposal-boards` | M | none | Generator, eleven proposal boards folded, Library row, History removed, briefs, pending rows, registry |
