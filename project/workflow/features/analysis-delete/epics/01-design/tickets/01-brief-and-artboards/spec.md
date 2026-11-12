# Ticket 01 · Brief v10 and the artboards for deleting an analysis

Feature: `analysis-delete` · Epic: `01-design` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-delete/brief.md` (the decisions; they are final)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-delete/proposal.py` (the proposal as drawn: markup, styles and copy to carry into the generator)
- `AGENTS.md` (rules 3, 4, 9, 10, 13)
- `.agents/skills/refine-canvas/SKILL.md` (step 5, "Reconcile, repo first"), `.agents/skills/design-brief/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`: walkthrough point 1 (library), "Artboards" table, "States", "Action catalog", "Decision log"
- `docs/design/mockups/analysis/build_analysis.py`: `b_folders`, `lib_table`, `lib_rows`, `confirm_box`, `block_menu`, the `files` and `boards` maps at the end
- `docs/design/05-pending.md` rows 16, 96, 107, 110, 183, 184, 185; `docs/design/03-artifacts.md`, the "Titration Analysis" row

## Requirement

Fold the confirmed proposal into the repo sources of the Analysis canvas and into the brief. Repo only: publishing to the canvas is ticket 02.

Generator and artboards (`docs/design/mockups/analysis/`):

1. Every library artboard drawn from the folders library gains a last column with a ⋯ button per row (`aria-label="Actions for <analysis>"`).
2. The status filter of those artboards has the three states of pending row 107: All, Draft, Published, Deprecated. Sample rows that were "Validated" become Draft. Counts stay consistent with the rows.
3. Five new artboards, registered in `canvas.json` after the last existing one, 1440 wide, in a new row with a `title1` note "Delete an analysis (2026-11-10)":
   - `Library-Delete-Menu` (A35): the ⋯ menu open on the draft "ED Prolonged TAT Orders": Move to…, a separator, Delete in the danger tone.
   - `Library-Delete-Published` (A36): the menu open on "Tests Pending at Discharge" (Published): Delete disabled, with "Deprecate it first." under it.
   - `Library-Delete-Box` (A37): the box under the row "ED Prolonged TAT Orders", danger tone: title "Delete “ED Prolonged TAT Orders”?", sentence "1 version, 6 runs and 2 documents are deleted with it. This cannot be undone.", buttons Cancel and Delete. The row's ⋯ is not drawn while the box is open; the folder's Rename and Ask stay.
   - `Library-Delete-Run` (A38): the same box with the error line "A run is in progress. Try again when it finishes." beside the buttons.
   - `Library-Delete-Used-By` (A39): the Utilization folder, the box under "Test Category Mix" (Deprecated): "4 versions, 38 runs and 1 document are deleted with it. This cannot be undone.", then the label "Used by", two rows that are links ("Laboratory Stewardship: Q3 2026 Executive Briefing" · Report, "Discharge pending-results reminder" · Hook) and "They will say that their source was deleted."
4. The proposal's styles move into the generator's own stylesheet with `an-` names; no hex colours, tokens only. The proposal's `Menu-Not-Owner` and `Menu-Deprecated` boards are not folded in.
5. Regenerate into a scratch root, validate with `check_dc.py`, copy the generated `.dc.html` files and `canvas.json` back into `docs/design/mockups/analysis/`.

Brief (`docs/design/modules/02-analysis/brief.md`, edited in place, v9 → v10):

6. Status and "Design:" lines: v10, canvas v28, 39 artboards.
7. Walkthrough point 1: the row's ⋯ menu holds Move to… and Delete; the rules (published is deprecated first; a draft or a deprecated analysis can be deleted; refused while a run is in progress); the box under the row, what it says, and that deletion is for good and takes the versions, runs, schedule and documents with it; "Used by" is drawn and built with Reports and Measured by. Remove the sentence that says the row menu was removed.
8. Lifecycle wording: where the brief still lists "Draft, Validated and Published" as states, say Draft, Published, Deprecated (row 107).
9. Artboards table: rows A35–A39. States: a row "Deleted elsewhere: the page says 'This analysis does not exist.' with the link back to Analyses."
10. Action catalog: a row "Delete an analysis | `preview_delete_analysis`, `delete_analysis` | proposes", and the sentence that for a published analysis the Assistant proposes one plan with two steps, Deprecate then Delete.
11. Decision log: one row `| 2026-11-10 | v10 | … |` in the format of the existing rows: bold headline, "(briefing of issue #167, proposal canvas of 2026-11-10)", the ten decisions of the feature brief in prose, and the *Why*. It states what was put off and where it lives: the owner rule and the administrator override (issue #169, row 185, including the undrawn disabled state "Only <owner> can delete this draft."), archiving (after the MVP), "source deleted" in Report and CDS Hooks (rows 183, 184).

Other design files:

12. `docs/design/05-pending.md`: row 107 notes that the Analysis library artboards now draw three states (leave its status as it is unless every item of the row is done); a dated integration note at the end, in the style of the existing ones: "2026-11-10: Analysis brief v10 (deleting an analysis, issue #167) raises rows 183, 184 and 185 and updates row 107."
13. `docs/design/03-artifacts.md`, "Titration Analysis" row: 39 artboards, brief v10, canvas v28, and in the Status cell "2026-11-10: v28 adds Delete in the library row menu, its box under the row and the Used by list (five artboards), the ⋯ column on the library, and three lifecycle states in the filter."

## Acceptance

1. `docs/design/mockups/analysis/` holds the five new `.dc.html` files and `canvas.json` registers 39 boards with `pages: []`.
2. Regenerating with `build_analysis.py` into a scratch root reproduces the repo's artboards byte for byte, and `check_dc.py` reports every artboard OK.
3. The new artboards carry the exact copy of requirement 3; no artboard of the library carries "Validated".
4. The brief has the v10 Decision log row naming #167 and #169, the A35–A39 rows and the action catalog row.
5. `03-artifacts.md` names v28 and 39 artboards; `05-pending.md` has the dated note.

## Constraints

- Vocabulary: Assistant, Conversation, Plan, Organization; "Delete" for a destructive removal, never "Remove" (AGENTS.md rule 9).
- Explanations never go inside an artboard; they go in the frame title and the brief.
- Sample data is Northgate Health; do not invent numbers an artboard already has. The signed-in person is Maya Okafor.
- Do not touch any other module's brief or mockups; effects on Report and CDS Hooks are rows 183 and 184, already written.
- Do not publish anything to a canvas. Do not edit `proposal.py`.

## Out of scope

- The Delete block box (row 96) and any artboard not named here.
- Drawing the owner rule.

## Definition of done

- `python3 -I docs/design/mockups/check_dc.py <scratch root>` is clean and the regenerated files equal the repo copies.
- No comment or doc line left stale by this change in the files touched.
- Nothing committed; the report lists the files touched.
