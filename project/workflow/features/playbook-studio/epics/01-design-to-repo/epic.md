# Epic 01 · Design to the repo

Feature: `playbook-studio` · Status: see `state.json`

## Goal

The proposal confirmed with the product owner on 2026-12-09 (a playbook is published for its Organization only, Publish off with its reason, published and installed in one step, Publish failed, a piece that no longer runs, the draft on the Playbooks page, New playbook with nothing yet, the Discard bin with its confirmation in place, Download in Source) is in the repo's design: the artboard sources and their generator, the Playbooks module brief, the feature brief and the canvas registry. Every later epic builds against the repo's design folder, not against the proposal.

## Why this is one testable unit

It is verified by opening files and running commands: the artboard check ends clean on 98 boards, the generator run on a copy gives the committed boards again, and the briefs and the registry carry the nine decisions. No server is involved.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py playbook-studio up
```

Open: `http://localhost:5774` (the web is not used by this epic; everything is read in `/home/andres/Helios/titration/.claude/worktrees/playbook-studio/docs/`). Ready when: `docs/design/mockups/conversation-first/project/` lists `Studio-Publish-Off.dc.html` and `Playbooks-Draft.dc.html`.

## Scenarios

### S1 · The boards are folded

- Given: the folder `docs/design/mockups/conversation-first/project/`
- When: the person lists it and runs `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first`
- Then: the check says 98 boards and every line ends `OK`; `Studio-Publish-Off`, `Studio-Published`, `Studio-Publish-Failed`, `Studio-Piece-Broken`, `Playbooks-Draft`, `Studio-Empty` and `Studio-Discard` exist; no proposal file name (`Main-…`, `About-Ready`, `Discard-Confirm`, `Source-Download`) was added

### S2 · The corrected boards

- Given: the Studio boards of a draft (`Studio`, `Studio-Report`, `Studio-Guide`, `Studio-Guide-Answered`, `Studio-Source`, `Studio-About` and the new ones except `Studio-Published`)
- When: the person opens them
- Then: each shows the bin "Discard this playbook" beside Close and the Try it tab disabled; `Studio-About` says "Who can install it" / "A playbook made here is for this Organization." / "Northgate Health" with no choice; `Studio-Source` has Download; the words "Everyone on Titration" are nowhere in the folder; every Playbooks board has New playbook enabled and the Drafts filter

### S3 · The generator is the source

- Given: a clean tree after the ticket
- When: the person copies `docs/design/mockups/conversation-first` to a scratch folder, runs `gen/patch_base.py` then `gen/build_all.py` there and compares the two `project` folders
- Then: there is no difference

### S4 · The briefs say what was decided

- Given: `docs/design/modules/12-playbooks/brief.md`, `docs/modules/12-playbooks/playbook-studio/brief.md` and `docs/design/03-artifacts.md`
- When: the person reads the Decision log, the artboards table and the registry row
- Then: the module brief is v3 with a row dated 2026-12-09 that carries the nine decisions and an artboards table of P1 to P21; the feature brief's States and Design gaps name the new boards and no longer say "for everyone on Titration"; the registry names version 66 with 98 artboards and says publishing it is owed

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-boards-brief-pending` | M | none | Generator, seven new boards (P15 to P21), the Studio and Playbooks boards corrected, module brief v3, feature brief, registry |
