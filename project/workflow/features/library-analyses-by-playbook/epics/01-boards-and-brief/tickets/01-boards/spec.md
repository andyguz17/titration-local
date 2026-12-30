# Ticket 01 · The boards of the Library

Feature: `library-analyses-by-playbook` · Epic: `01-boards-and-brief` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/11-library/library-analyses-by-playbook/brief.md`
- `docs/design/modules/11-library/brief.md`
- `.agents/skills/refine-canvas/SKILL.md` step 5, `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/mockups/artboard-contract.md`
- `docs/design/mockups/conversation-first/gen/library_boards.py` (empty, no result, loading, error), `gen/after_demo/block3.py` (`b34`, `b36`, `STICKY`), `gen/after_demo/__init__.py`, `gen/split.py`, `gen/build_all.py`

Where the repo's feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

Change the generator in `docs/design/mockups/conversation-first/gen/`, never only the generated files. L1 and L2 do not change.

1. **The four states in the two tabs.** `Library-Empty`, `Library-No-Result`, `Library-Loading` and `Library-Error` are redrawn inside the panel of the tab Analyses, with the head, the sentence, the tabs and the line of controls of L1. Empty: "Analyses 0", "Reports 0", "Nothing saved yet", "An analysis is listed here once you save it to the Library from its conversation." No result: "No analysis matches this search", "Nothing saved has “hba1c” in its name, its playbook or its owner.", Clear search; both counts 0. Loading: the six column names and skeleton rows of one line, no counts. Error: the text of today, no counts.
2. **Three new boards**, at the end of the Library row so no number moves:
   - `Library-By-Date` (L8): By date chosen; the six analyses of L1 in one list without headings, newest update first, the same six columns and nothing about the playbook.
   - `Library-Folded` (L9): L1 with the first group folded: its heading alone, the chevron pointing right, the two other groups open.
   - `Library-Reports-Empty` (L10): the tab Reports open and empty: "No reports yet", "A report is listed here once you make one from a saved analysis."
3. The `STICKY` of block 3 says By date and the folded group in its own style.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The artboard check says `order ok: True`, with three more boards than `main` and no new problem line.
2. The three new files exist and hold what is described above.
3. The four states hold the tabs and no longer say All.
4. Running the generator twice leaves no difference between the two runs.

## Constraints

- Rule 10: the boards draw these decisions and nothing more. Sample data is the boards' own.
- The canvas is public: this ticket does not publish. The orchestrator does.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- The Reports table (`library-reports-tab`).
- L3, which still draws an earlier header.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- The artboard check is clean and the generator is idempotent.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
