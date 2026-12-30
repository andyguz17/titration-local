# Ticket 01 · The Study boards with what was made and used, and open flags

Feature: `study-resources` · Epic: `01-design-and-decisions` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 3, 4, 8, 10)
- `.agents/skills/mockup-artboards/SKILL.md` and `.agents/skills/refine-canvas/SKILL.md` (step 5, repo first)
- `docs/design/mockups/conversation-first/gen/study_boards.py`, `study_data.py`, `study.css`
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/proposal/build.py` and `/home/andres/Helios/titration/.claude/workflow/features/study-resources/proposal/project/*.dc.html`: the approved proposal, composed over the current boards. It is the reference for markup, copy, sample data and styles
- `/home/andres/Helios/titration/.claude/workflow/features/study-resources/brief.md`, section "Boards approved"

## Requirement

Fold the approved proposal into the generator of the Study boards so that `gen/patch_base.py` then `gen/build_all.py` write them. The proposal's `build.py` patches the generated boards; here the same result comes from `study_boards.py`, `study_data.py` and `study.css` themselves. Boards: `Study` (flat "Needs attention" list with the marks Agent and By hand and "Show everything"; the switch Conversations / What it made and used, opening on Conversations), `Study-Conversation` (section "What it made and used", the mark of who found each flag, "Copy a review request"), new `Study-Conversation-Picked` and `Study-Conversation-Flagged`, `Study-Question` (steps in plain words, the line of what the step touched, the flag left by an agent with Remove, "Flag this step"), new `Study-Question-Flagging`, new `Study-Resource`. `Study-Question-Agent`, `Study-Off`, `Study-Empty` and `Study-Error` keep working with the new generator. Register the new boards in `canvas.json` beside the other Study boards and update the artboards table of `docs/design/modules/13-study/brief.md`, its walkthrough and its Decision log (one row with the list in the feature brief, "Boards approved"), and the row of the canvas in `docs/design/03-artifacts.md` (next version, what changed).

## Acceptance

Observable statements; the validator checks them from the outside.

1. After `python3 -I gen/patch_base.py` and `python3 -I gen/build_all.py` (run as the skill says), `docs/design/mockups/conversation-first/project/` holds `Study-Resource.dc.html`, `Study-Conversation-Picked.dc.html`, `Study-Conversation-Flagged.dc.html` and `Study-Question-Flagging.dc.html`.
2. `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` reports no error for any Study board ("has {{ holes" is expected on the boards that work on Play).
3. `Study.dc.html` has no group headings "Urgent", "Watch", "Note" in the list "Needs attention" and no row "Everything"; it has "Show everything".
4. Running the generator twice leaves no diff.

## Constraints

- The sample data stays coherent across the boards (Northgate Health, the week of 14 to 20 December 2026; the figures of the proposal).
- No inline hex colours; tokens only. Styles go in `study.css` between its markers.
- On the board `Study` the lower list opens on Conversations (the proposal opened it on the other list only to show it).
- Words on screen and in files: Study, Conversation, question, step, view, calculation, SQL query, SQL view, flag. Never "turn", "cycle", "trace", "request", "chat", "resource" as a label on screen (the boards say "What it made and used").
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Publishing the canvas and deleting the proposal canvas: the orchestrator does both after this ticket.
- Any change to boards that are not Study boards.

## Definition of done

- `check_dc.py` is clean for the folder.
- Nothing committed; the report lists the files touched.
