# Ticket 01 · The Study boards and the design brief

Feature: `assistant-study` · Epic: `01-design-and-decisions` · Size: M · Depends on: none

Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` (branch `feat/assistant-study`). Every path below is relative to it unless it is absolute.

## Read first

- `AGENTS.md` (rules 4, 5, 9, 10, 19)
- `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/design-brief/SKILL.md`
- `docs/design/mockups/README.md`, `docs/design/mockups/artboard-contract.md`
- `docs/design/mockups/conversation-first/gen/build_all.py` and one existing module of boards, for example `gen/library_boards.py`
- The approved proposal: `/home/andres/Helios/titration/.claude/workflow/features/assistant-study/proposal/gen.py` (the generator), `/home/andres/Helios/titration/.claude/workflow/features/assistant-study/proposal/project/*.dc.html` (its three boards) and the four pictures beside it
- `docs/modules/13-study/assistant-study/brief.md`
- `docs/design/modules/11-library/brief.md` as the model of a module brief

## Requirement

Fold the approved proposal into the product's design. Add a generator module for Study to `docs/design/mockups/conversation-first/gen/` that draws `Study.dc.html`, `Study-Conversation.dc.html` and `Study-Question.dc.html` as approved, and four more boards the proposal did not draw: `Study-Off.dc.html` (the record is off), `Study-Empty.dc.html` (on, no question yet in the period), `Study-Error.dc.html` (the record could not be read, with Try again) and `Study-Question-Agent.dc.html` (a question where the Assistant handed work to the Document reader: a third lane). The styles move from the proposal's inline block into `conversation-first.css` between markers "study". Register the boards in `canvas.json` as a row "Study" with ids ST1 to ST7. Write `docs/design/modules/13-study/brief.md` (summary, personas, walkthrough and why for each screen, states, the six insights with their rule and urgency, vocabulary, artboards table, decision log) and add the module to `docs/design/00-product-map.md` (module list) and the canvas row in `docs/design/03-artifacts.md` with the next version. The orchestrator publishes the canvas and deletes the proposal canvas; the implementer does not.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `docs/design/mockups/conversation-first/project/` holds the seven boards named above and `canvas.json` lists each of them.
2. `python -I docs/design/mockups/check_dc.py` on the generated folder reports every board OK apart from the holes of boards that work on Play.
3. `docs/design/modules/13-study/brief.md` exists and names the seven boards, the six insights and the three levels of urgency.
4. No board shows the words turn, cycle, trace or request.

## Constraints

- The approved look is not redesigned: same layout, colours, words and motion as the proposal. The four new boards reuse its parts.
- The three levels of urgency keep their colours: Urgent rose (series 5), Watch amber (series 4), Note grey (series 6). Those colours mean urgency only where a flag is drawn.
- The off, empty and error boards follow the Library's boards of the same states (`Library-Empty.dc.html`, `Library-Error.dc.html`, `Library-Loading.dc.html`).
- Sample data stays Northgate Health; the figures of a board agree with each other.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Publishing to the canvas (the orchestrator does it).
- Any change to boards of other modules.

## Definition of done

- The generator regenerates the folder without a diff.
- No local screenshots in the repository.
- Nothing committed; the report lists the files touched.
