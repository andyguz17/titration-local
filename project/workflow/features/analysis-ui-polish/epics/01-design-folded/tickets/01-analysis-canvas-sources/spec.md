# Ticket 01 · Analysis canvas sources: the block head, the confirmation boxes, the chart scale

Feature: `analysis-ui-polish` · Epic: `01-design-folded` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 4, 8, 9, 10, 13)
- `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/mockups/artboard-contract.md`, `docs/design/mockups/README.md`
- `docs/design/mockups/analysis/build_analysis.py`: `ed_panel`, `ed_detail`, `b_manual`, `b_clinical`, `chart_svg`, `b_chart`, `b_document`, `VERS`, `b_history`, `b_publish`, the `files`, `rows` and `ROW_TITLES` tail
- `.claude/workflow/features/analysis-ui-polish/proposal.py`: the generator of the confirmed proposal canvas. Its `ed_panel2`, `more_menu`, `chart_wide`, `box`, `b_head_a`, `b_head_a_clinical`, `b_history_restore`, `b_publish_deprecate` and `PP_CSS` are the reference for this ticket. Port them into `build_analysis.py`; never load `proposal.py` from it; do not keep the `pp-` class prefix (use `an-`).
- `.claude/workflow/features/analysis-ui-polish/brief.md`, decisions 1, 2, 4 and 5
- `docs/design/05-pending.md` rows 16 and 109

## Requirement

The Analysis generator writes the sources of the next canvas version:

1. **Two-line head for block details.** `ed_panel` gains a stacked form (a parameter or a sibling helper): first line a meta group (the `an-label` kind, an optional status "Unsaved changes" in the warning colour, optional badges such as the clinical draft tag) on the left and the actions in one non-wrapping row on the right; second line the title at full width. Every artboard whose detail is a block uses it: the `Workbook-Editor*` family, `Workbook-Manual`, `Workbook-Clinical`, `Workbook-Task` and the Plan and Question boards that show a block detail. Details that are not a block (History, Publish, Runs, Drill-Down, the view profile) keep today's head.
2. **The decided actions.** `ed_detail` draws, in this order: an icon button "Remove from document" pressed (the block is in the Document), the ✦ n conversations pill when n > 0, a button "Ask to add" with the spark icon, "Code", "Run block", and the ⋯ icon button "Block actions". A Commentary block has no Code and no Run block.
3. **Three new artboards**, in a new last row titled "Polish decided 2026-11-05: block actions, Restore and Deprecate confirmed in place":
   - `Workbook-Editor-Actions.dc.html`: block 1 Commentary as the editor sees it, status "Unsaved changes" and the badge "Clinical draft · changes requested" on the first line, the ⋯ menu open with Add block after (chevron), Move up, Move down, a separator, Delete block in the danger colour; the block list row 1 in its clinical state; the head tag "1 clinical draft". Frame title: `2.3 The block actions menu: Add block after, Move up, Move down, Delete block; the badges stay on the first line`.
   - `History-Restore.dc.html`: `History` with v1.3.0 selected, the head actions gone, and at the top of the detail body a box (max 520px, raised surface, border, title "Restore version 1.3.0?" 14/600, the sentence "A new version 1.3.1 will be saved with its content. Unsaved changes on this page will be lost." 13 muted, Cancel and Restore right-aligned inside). Frame title: `2.6 Restore confirmed in place: the box under the head, the actions hidden while it is open`.
   - `Publish-Deprecate.dc.html`: `Publish` with the same box 28px under the Publish line, danger tone (border and confirm button in the danger colour), title "Deprecate this analysis?", sentence "Scheduled runs stop and every view shows the notice. Reports that cite its versions keep working.", Cancel and Deprecate. Frame title: `2.8 Deprecate confirmed in place: the same box in its danger tone`.
4. **Charts at one CSS pixel per unit.** `chart_svg` takes the drawn width: the SVG has `width="<w>" height="200"`, `viewBox="0 0 <w> 200"`, `style="display:block;max-width:100%"`, the data area stretched between the fixed margins, the labels unchanged at 10px and 11px. The Editor block detail draws it at 900, the Document at 1000, every other caller at 640 (their look does not change).
5. **The Working copy row** of `History.dc.html` reads "Unsaved changes" with the meta "2 blocks changed" (pending row 109); "Autosaved" disappears.
6. `canvas.json` lists the three new boards in the new row; nothing else moves. The generated `project/*.dc.html` and `canvas.json` are copied back to `docs/design/mockups/analysis/` so a regeneration produces no diff. New CSS goes into the generator's `CSS` block under the `an-` prefix.

The orchestrator publishes the full set to https://claude.ai/artifact/HPqdZsw4memrem9SJnHWx6 with the Artifact tool once this ticket is validated; this ticket delivers the sources.

## Acceptance

1. `python3 -I docs/design/mockups/analysis/build_analysis.py <root>` prints `written [...]` including `Workbook-Editor-Actions.dc.html`, `History-Restore.dc.html` and `Publish-Deprecate.dc.html`; `python3 -I docs/design/mockups/check_dc.py <root>` prints `OK` for every artboard and a board count three above the count of the committed `canvas.json` on `origin/main` at the start of the ticket.
2. `diff -r <root>/project docs/design/mockups/analysis -x build_analysis.py -x __pycache__` prints nothing.
3. In `Workbook-Editor.dc.html` the detail head contains, in this order, `aria-label="Remove from document"`, `Ask to add`, `Code</button>`, `Run block</button>`, `aria-label="Block actions"`, and the `<h2 class="an-detail__t"` comes after the `an-actions` element of that head.
4. `Workbook-Manual.dc.html` contains `Unsaved changes` in the head's first line (before the `<h2`).
5. `Workbook-Editor-Actions.dc.html` contains `Clinical draft · changes requested`, `Unsaved changes`, `Add block after`, `Move up`, `Move down`, `Delete block`, and does not contain `Run block`.
6. `History-Restore.dc.html` contains `Restore version 1.3.0?` and `Unsaved changes on this page will be lost.` and does not contain `>Open read-only<`; `History.dc.html` does not contain `Autosaved` and contains `2 blocks changed`.
7. `Publish-Deprecate.dc.html` contains `Deprecate this analysis?` and `Scheduled runs stop and every view shows the notice.`
8. `Workbook-Document.dc.html` contains `viewBox="0 0 1000 200" width="1000" height="200"`; `Workbook-Editor.dc.html` contains `viewBox="0 0 900 200" width="900" height="200"`; `Main-Answer.dc.html` still contains `viewBox="0 0 640 200"`.
9. No file under `<root>/project` contains `pp-`.

## Constraints

- Tokens only, never hex; sample data is Northgate Health, Q3 2026; no new numbers beyond those in the proposal.
- Vocabulary: Assistant, Conversation, Save version; never "chat", "commit" or "mapping" in new copy.
- Reuse the generator's helpers; shared Shell markup stays in the Shell generator.
- Do not change the artboards of other modules; the Report, CDS, Tasks and Data generators load this one, so keep every existing helper name and signature callable as before (a new parameter must have a default).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The brief, `05-pending.md` and `03-artifacts.md` (ticket 02).
- Publishing (the orchestrator).
- Any `.dc.html` edited by hand: everything comes from the generator.
- The delete-block confirmation and the block error state (pending rows 96 and 16, still undrawn).

## Definition of done

- Acceptance 1–9 hold from the worktree root.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
