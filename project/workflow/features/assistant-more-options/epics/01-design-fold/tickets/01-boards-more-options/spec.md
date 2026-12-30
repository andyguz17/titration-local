# Ticket 01 · Boards and briefs: more options as pages

Feature: `assistant-more-options` · Epic: `01-design-fold` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 3, 4, 5, 9, 10, 13)
- `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md` (step 5), `.agents/skills/design-brief/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/brief.md` (decisions 3 to 13)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/proposal/build.py`, `project/M1-Pages-New.dc.html`, `project/M2-Pages-First.dc.html` and the pictures `M1-Pages-New.png`, `M2-Pages-First.png` beside it: the approved proposal, drawn from this generator
- `docs/design/mockups/conversation-first/gen/after_demo/block6.py` (`b62`, `options`, `before`, `choose_block`, `STICKY6`, `ROW6`), `after_demo.css`, `common.py`, `analysis.py`
- `docs/design/mockups/conversation-first/gen/build_all.py`, `docs/design/mockups/check_dc.py`, `docs/design/mockups/reference_shots.py`
- `docs/modules/02-analysis/assistant-more-options/brief.md`, `docs/design/modules/02-analysis/brief.md` (artboards table, Decision log), `docs/design/03-artifacts.md`, `docs/design/05-pending.md` (rows 323 to 329)

## Requirement

Fold the approved proposal into the generator of the conversation-first canvas, regenerate its project folder and bring the briefs in line.

- `Options-More.dc.html` (A21) becomes proposal board M1: the page of the analysis with the block of options in place (as A20), the line above the heading "Options 2 of 2 · you asked “show how it changes over the weeks”", the four options of today's A21, the page dots under them (second one current), the line "3 chosen" with the three names each with a small cross, the foot with Cancel, "Add these 3 + 2 chosen" and "Add the 3 chosen", then the field holding the sentence and "More options". No band, no "Back to the analysis", no grey line with a chevron. The foot line reads "Drawn with your data. Hover a chart to read its values."
- One new board from M2, `Options-More-First.dc.html`, at the end of the Analysis row so that no board changes its number: the first four options with two ticked, "Options 1 of 2 · the first ones", first dot current, "Add these 4 + 1 chosen", "Add the 3 chosen". Title: "Back on the first options: what was ticked is still ticked and can be changed".
- The styles the proposal injects (`.pm-*`) move into `after_demo.css` with the `px-` prefix; `.px-before` and its markup go away if nothing else uses them.
- `STICKY6` says: more options arrive as a new page of the same block; page dots under the options; what is chosen on any page is named above the buttons; the middle button adds what is in view plus what is chosen elsewhere and says the count.
- The feature brief follows decisions 1 to 13: Behaviour, States (Loading, Empty and Error are now described), Scenarios S3 and S5, Acceptance, Components, Contracts; its Design gaps keep only what rows 327 to 329 hold; Design sources name the new board and its picture. Do not touch its `Status:` line.
- `docs/design/modules/02-analysis/brief.md`: artboards table (A21 text, the new board with its number), States, and one Decision log row with decisions 1 to 4 and the date 2026-12-14. `docs/design/03-artifacts.md`: next canvas version, with the line of what changed. Pending row 323 already narrowed; leave rows 327 to 329 as they are.
- Reference pictures of the feature brief regenerated with `reference_shots.py` (`Options-More.png`, the new board's picture).

## Acceptance

Observable statements; the validator checks them from the outside.

1. `python3 -I docs/design/mockups/conversation-first/gen/build_all.py` (run the way `mockup-artboards` says) regenerates the project folder and a second run leaves `git status` unchanged.
2. `python3 -I docs/design/mockups/check_dc.py` on the generated root reports no problem.
3. `project/Options-More.dc.html` contains "not in the analysis yet", "Options 2 of 2", "3 chosen", "Add these 3 + 2 chosen", "Add the 3 chosen", "Cancel" and "Not possible with your data", and contains neither "Back to the analysis" nor "options shown before".
4. `project/Options-More-First.dc.html` exists and contains "Options 1 of 2", "Add these 4 + 1 chosen" and "Bars, highest first".
5. `project/canvas.json` lists the new board last in the Analysis row and every board that existed keeps its title, number included.
6. No generated board contains "pm-" class names; `project/conversation-first.css` holds the new rules between the "after the demo" markers.
7. `docs/modules/02-analysis/assistant-more-options/brief.md` does not contain "chevron" and contains "Add these 3 + 2 chosen"; `docs/modules/02-analysis/assistant-more-options/reference/Options-More-First.png` exists.
8. `docs/design/03-artifacts.md` and the "Design:" line of `docs/design/modules/02-analysis/brief.md` name the same canvas version, one above the one on `origin/main`.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words. No explanations inside an artboard.
- `conversation-first.css` is written by the generator, never by hand.
- A22 (`Options-Filters`) is not redrawn (pending row 323); it must still generate.
- Do not publish to the canvas and do not delete the proposal canvas: the orchestrator does both after this ticket (publish the full project folder, then delete).
- The dots are drawn still; the motion is described in `STICKY6`, not animated on the board.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Redrawing A20, A22 or the boards of another block.
- Any product code.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `python3 -I docs/design/mockups/check_dc.py` is clean on the regenerated boards.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
