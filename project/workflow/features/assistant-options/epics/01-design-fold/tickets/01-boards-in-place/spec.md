# Ticket 01 · Boards: options inside the analysis

Feature: `assistant-options` · Epic: `01-design-fold` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 3, 9, 10, 13)
- `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md` (step 5.1 only)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/brief.md` (decisions 2, 3, 10, 13)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/proposal/build.py` and the three `P*.dc.html` and `P*.png` beside it: the approved proposal, drawn from this generator
- `docs/design/mockups/conversation-first/gen/after_demo/block6.py` (`b61`, `options`, `CHOOSING`, `STICKY6`, `ROW6`), `__init__.py` (`PLACE`), `after_demo.css`, `common.py`, `analysis.py`
- `docs/design/mockups/conversation-first/gen/build_all.py`, `docs/design/mockups/check_dc.py`

## Requirement

Fold the approved proposal into the generator of the conversation-first canvas and regenerate its project folder.

- `Options.dc.html` (A20) becomes proposal board P1: the page of the analysis with the block of options after the trend and the table of tests below it; default filter bar in its place; no band, no "Back to the analysis". Foot: the line, then Cancel, Add all, Add the 2 chosen. The line reads "Drawn with your data. Hover a chart to read its values." The Assistant's answer reads as on P1.
- Two new boards from P2 and P3: `Options-Chosen.dc.html` ("After Add the 2 chosen: both are in that place, as version 2") and `Options-Cancelled.dc.html` ("After Cancel: the analysis as it was, still version 1"). They go at the end of the Analysis row, so that no existing board changes its number.
- The styles the proposal injects (`.pp-choose`, `.pp-fig`) move into `after_demo.css` under names with the `px-` prefix; no board carries its own style block for them.
- `STICKY6` says: the options are shown inside the analysis, in the place where they will go, the analysis stays whole around them and unchanged; Cancel chooses none; nothing is ticked when they arrive. It no longer says the options take the artifact's place nor names Back to the analysis.
- `Options-More.dc.html` and `Options-Filters.dc.html` are not redrawn (pending row 323); they must still generate.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `python3 -I docs/design/mockups/conversation-first/gen/build_all.py` (run the way `mockup-artboards` says) regenerates the project folder and a second run leaves `git status` unchanged.
2. `python3 -I docs/design/mockups/check_dc.py` on the generated root reports no problem.
3. `project/Options.dc.html` contains "not in the analysis yet", "Cancel", "Add all", "Add the 2 chosen" and "Drawn with your data. Hover a chart to read its values.", and does not contain "Back to the analysis".
4. `project/Options-Chosen.dc.html` contains "Version 2" and "Each service against the hospital share of 18.6%, in points"; `project/Options-Cancelled.dc.html` contains "Version 1" and no "px-opts".
5. `project/canvas.json` lists both new boards last in the Analysis row, and every board that existed keeps its title, number included.
6. `project/conversation-first.css` holds the new rules between the "after the demo" markers and no generated board contains "pp-choose".
7. The rule text of block 6 in `block6.py` contains "Cancel" and does not contain "Back to the analysis returns to it".

## Constraints

- Vocabulary of AGENTS.md rule 9; plain words; no explanations inside an artboard.
- `conversation-first.css` is written by the generator, never by hand.
- Boards A21 and A22 keep drawing the band; do not touch `CHOOSING` for them.
- Do not publish to the canvas: the orchestrator does it.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Redrawing A21, A22 or A23.
- Changing any other block of the generator.
- Briefs, pending rows and pictures (next ticket).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `python3 -I docs/design/mockups/check_dc.py` is clean on the regenerated boards.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
