# Ticket 01 · Boards and briefs: only new things are offered

Feature: `assistant-options-non-chart` · Epic: `01-design-only-new` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 19, 20, 21)
- `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/design-brief/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` (decisions 1, 2, 4 to 7; "Design gaps recorded")
- `docs/modules/02-analysis/assistant-options-non-chart/brief.md`
- `docs/design/modules/02-analysis/brief.md` (item 22 and the rows A22, A34, A35 of its board table)
- `docs/design/mockups/conversation-first/gen/after_demo/block6.py`, `after_demo.css`, `__init__.py`, and `project/canvas.json`
- `git show 6021693b` in the worktree: the commit that drew what this ticket takes back

## Requirement

The design sources show a choice of new things only.

- Board A22 (`Options-Filters`): the conversation and the page stay as drawn. The Assistant's sentence no longer lists what the page already lets the person choose as options; it says the data allows two more choices and one it cannot offer. The block inside the analysis has the label "The Assistant is waiting for your choice · not in the analysis yet" and three options: "Sent out or in house" (ticked, line "27% of pending tests are sent out"), "Day of discharge" (line "weekdays or weekends") and "Ordering clinician" (not possible, with its reason). No option for Period, Hospital or Service; no "On the page today · " and no "New · "; no foot line that counts. Buttons: "Cancel", "Add all", "Add the 1 chosen"; the field "None of these? Say what you want instead" and "More options".
- Board `Options-Filters-Unticked` is deleted: its generator code, its `.dc.html`, its entry in `canvas.json`, its reference picture and every mention in the briefs. The ids of the boards that follow stay continuous (the board after choosing takes the freed id).
- Board `Options-Filters-Chosen`: the answered line names only "Sent out or in house"; the Assistant's sentence, the fourth control and Version 2 stay.
- CSS that only the removed form used is removed from `after_demo.css` and the generated `conversation-first.css`.
- `docs/design/modules/02-analysis/brief.md`, `docs/modules/02-analysis/assistant-options-non-chart/brief.md` and `docs/design/03-artifacts.md` say what the boards now draw: options are only new things, nothing arrives ticked, the block is the one of charts with no drawings, and taking something off the page is asked in words and done as one version. The feature brief's Decision log records the owner's decision of 2026-12-15 that reverses "unticking takes it off the page".
- `docs/design/05-pending.md`: row 331 keeps its open question (the field's text given by the Assistant) without the words about a choice with something on the page; one new row at the end, in the file's format: "A control added to the page by a choice may land anywhere on the page and move only part of its figures (observed 2026-12-15, manual validation: an age choice added under the first table moved only its own table). Open: the Assistant's judgement today", module Analysis, status open.
- The reference pictures under `docs/modules/02-analysis/assistant-options-non-chart/reference/` are regenerated for the two boards that stay.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The generator runs clean and regenerating changes nothing that is committed.
2. `Options-Filters.dc.html` has "Add the 1 chosen", "Add all" and "not in the analysis yet", and has none of "On the page today", "New · ", "Use the", "unchanged until you choose".
3. No file `Options-Filters-Unticked` exists in the project folder, in `canvas.json`, in the briefs or among the reference pictures.
4. `Options-Filters-Chosen.dc.html` shows "Version 2" and does not name Period, Hospital and Service as chosen.
5. Neither brief has "On the page today", "leaves the page" or "Use the N chosen" as current behaviour; the feature brief says removal is asked in words.
6. `docs/design/05-pending.md` has the new row and row 331 has no "something already on the page".

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- Boards are generated: edit the generator and regenerate; never edit a generated `.dc.html` by hand. After regenerating, grep the generated board for the new texts before reporting.
- Do not publish the canvas; the orchestrator does it.
- Follow the existing structure of the generator; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Product code, the ADR and the Assistant's guidance (epic 02).
- `ROADMAP.md` and the `Status:` of the feature brief.

## Definition of done

- `python3 -I docs/design/mockups/conversation-first/gen/build_all.py` and `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first/project` are clean for the two boards.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
