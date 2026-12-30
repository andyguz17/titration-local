# Ticket 01 · Boards and briefs: the choice for what is not a chart

Feature: `assistant-options-non-chart` · Epic: `01-design-fold` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 3, 4, 5, 9, 10, 13, 21)
- `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md` (step 5), `.agents/skills/design-brief/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` (decisions 1 to 15)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/proposal/build.py`, `project/F1-Filters-In-Place.dc.html`, `project/F2-Filters-Unticked.dc.html`, `project/F3-Filters-Chosen.dc.html` and the pictures beside `build.py`: the approved proposal, drawn from this generator
- `docs/design/mockups/conversation-first/gen/after_demo/block6.py` (`b63`, `fcard`, `filters`, `CHOOSING`, `choose_block`, `STICKY6`, `ROW6`), `after_demo.css`, `common.py`, `analysis.py`
- `docs/design/mockups/conversation-first/gen/build_all.py`, `docs/design/mockups/check_dc.py`, `docs/design/mockups/reference_shots.py`
- `docs/modules/02-analysis/assistant-options-non-chart/brief.md`, `docs/design/modules/02-analysis/brief.md` (point 22, artboards table, Decision log), `docs/design/03-artifacts.md`, `docs/design/05-pending.md` (rows 323, 330 to 332)

## Requirement

Fold the approved proposal into the generator of the conversation-first canvas, regenerate its project folder and bring the briefs in line.

- `Options-Filters.dc.html` (A22) becomes proposal board F1: the page of the analysis with its three controls, then the block of options, then the analysis whole. The block's label reads "The Assistant is waiting for your choice · the page is unchanged until you choose"; six options with no drawing as today's A22; the foot "3 on the page today, 1 new chosen." with "Cancel" and the primary "Use the 4 chosen"; the field and "More options". No band, no "Back to the analysis". The Assistant's answer in the conversation is the one of F1.
- Two new boards at the end of the Analysis row, so that no board changes its number: `Options-Filters-Unticked.dc.html` from F2 (Hospital unticked, "2 on the page today, 1 new chosen. Hospital leaves the page.", "Use the 3 chosen") and `Options-Filters-Chosen.dc.html` from F3 (Version 2, four controls at the top, the answered line and the answer in the conversation).
- Against the proposal, by decision 3: the field's placeholder is "None of these? Say what you want instead" and the composer's placeholder is "Or say which one you want in your own words" on the two boards that wait.
- The styles the proposal injects (`.pf-*`) move into `after_demo.css` with the `px-` prefix. `CHOOSING` goes away if nothing else uses it.
- `STICKY6` gains, in the board's own style: an option may have nothing to draw; what the page already has arrives ticked and unticking it takes it off the page; such a choice has Cancel and one button that counts what the page will have; the block does not know what is being chosen.
- The feature brief follows decisions 1 to 15 and the contract section of the workflow brief: Outcome, Design sources (the two new boards and their pictures), Scope, Behaviour, States, Components, Contracts, Scenarios (S4 names what the person sees; S5 becomes Cancel), Acceptance; its Design gaps keep only what rows 330 to 332 hold. Do not touch its `Status:` line.
- `docs/design/modules/02-analysis/brief.md`: point 22, the artboards table (A22 text, the two new boards with their numbers), States, and one Decision log row with decisions 1 to 3 and the date 2026-12-15. `docs/design/03-artifacts.md`: next canvas version, with the line of what changed.
- Reference pictures of the feature brief regenerated with `reference_shots.py`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `python3 -I docs/design/mockups/conversation-first/gen/build_all.py` (run the way `mockup-artboards` says) regenerates the project folder and a second run leaves `git status` unchanged.
2. `python3 -I docs/design/mockups/check_dc.py` on the generated root reports no new problem.
3. `project/Options-Filters.dc.html` contains "the page is unchanged until you choose", "Cancel", "Use the 4 chosen", "3 on the page today, 1 new chosen." and "None of these? Say what you want instead", and contains neither "Back to the analysis" nor "filter by".
4. `project/Options-Filters-Unticked.dc.html` contains "Hospital leaves the page." and "Use the 3 chosen"; `project/Options-Filters-Chosen.dc.html` contains "Version 2" and "Sent out and in house".
5. `project/canvas.json` lists the two new boards last in the Analysis row and every board that existed keeps its title, number included.
6. No generated board contains "pf-" class names.
7. The feature brief contains "leaves the page" and does not contain "Back to the analysis"; its `reference/` folder holds a picture for each of the three boards.
8. `docs/design/03-artifacts.md` and the "Design:" line of `docs/design/modules/02-analysis/brief.md` name the same canvas version, one above the one on `origin/main`.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words. No explanations inside an artboard.
- `conversation-first.css` is written by the generator, never by hand.
- Do not publish to the canvas and do not delete the proposal canvas: the orchestrator does both after this ticket (publish the full project folder, then delete).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Redrawing A20, A21 or the boards of another block.
- Any product code.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `python3 -I docs/design/mockups/check_dc.py` is clean on the regenerated boards.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
