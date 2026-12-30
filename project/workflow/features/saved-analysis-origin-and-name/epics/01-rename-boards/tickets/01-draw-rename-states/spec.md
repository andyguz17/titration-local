# Ticket 01 · Draw the undrawn states and fold them into the briefs

Feature: `saved-analysis-origin-and-name` · Epic: `01-rename-boards` · Size: M · Depends on: none

## Read first

- `docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md` (the feature brief; Behaviour, States, Acceptance)
- `/home/andres/Helios/titration/.claude/workflow/features/saved-analysis-origin-and-name/brief.md`, "Decisions from the briefing"
- `AGENTS.md` (rules 1, 9, 10, 13, 19)
- `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/design-brief/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md` (the reconcile part; the owner's decisions are already taken, in the workflow brief)
- `docs/design/mockups/conversation-first/gen/after_demo/block3.py` (`SAVED_SUB`, `STICKY`), `block4.py`, `block6.py` lines 390-400, `analysis.py`
- `docs/design/mockups/conversation-first/project/Saved-Opened.dc.html` (A24), `Artifact-Saved.dc.html` (A5), `Artifact-Save-Failed.dc.html`, `canvas.json`
- `docs/design/modules/02-analysis/brief.md` (states A5 and A24, the list of artboards, the decision log), `docs/design/05-pending.md` rows 213, 236, 334, 335, 336

## Requirement

Draw, with the generators and following the header of A24, five artboards in the Analysis section of the conversation-first canvas sources, numbered after the last analysis board:

1. The name being edited: the title of the header is a text box holding the name, the rest of the header as A24.
2. A name taken: the same box, and under it one line of error text: "Another analysis from this playbook already has that name."
3. Save refused: a draft from a playbook (header of A20) where Save to Library did not save, in the place and form `Artifact-Save-Failed` uses, with the text "Another analysis from this playbook already has this name. Rename this one, then save it."
4. Saved, no playbook: the header of a saved analysis with the subtitle "Analysis · saved in the Library · made by the Assistant, no playbook".
5. Saved unchanged: the header of a saved analysis whose subtitle is "Analysis · saved in the Library · started from the playbook Tests Pending at Discharge 1.0.0" (no ", changed here").

Reword `Artifact-Saved` (A5) and the saved subtitle of `block6.py` to A24's words with the version. Add the boards to `canvas.json`, and to the design brief of the Analysis module: one state line each, the artboards table, and one decision-log row dated 2026-12-15 with decisions 1 to 11 of the workflow brief in plain words. In the feature brief, replace the "Design gaps" that are now settled by what was decided, fill the States rows "Renaming", "A name already taken" and "Saved, no playbook", and note in row 236 of `05-pending.md` that the header rename is drawn (the row stays open for delete and the Library).

## Acceptance

Observable statements; the validator checks them from the outside.

1. The five artboards exist as generated `.dc.html` files listed in `canvas.json`, each carrying its exact text above.
2. `Artifact-Saved.dc.html` reads "saved in the Library" and "started from the playbook", and no generated board of an analysis reads "· in the Library · from the playbook" (the boards of a report, `Report-*`, keep their words).
3. The design brief of the Analysis module names the five boards and has a 2026-12-15 decision-log row; the feature brief's States table no longer says "Not drawn" for Renaming and A name already taken.
4. The repo's artboard check for the mockup folder passes.

## Constraints

- The boards are generated: edit the generators and run them; never hand-edit a generated `.dc.html`. Grep the generated files for the new text before reporting.
- No new control, tag or second line in the header: the box replaces the title in place; the error is one line of text.
- Notes for the reader go outside the artboard.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, Library, playbook.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Publishing to the Claude Design canvas (the orchestrator does it).
- Renaming in the Library, a menu, a pencil button.
- Any product code.

## Definition of done

- The generators run clean and the artboard check of the mockup folder passes.
- No comment or note in the briefs describes history that is no longer true.
- Nothing committed; the report lists the files touched.
