# Ticket 03 · Briefs and registry

Feature: `conversation-order-and-scroll` · Epic: `01-design-folded` · Size: S · Depends on: `01-design-folded/01-analysis-canvas-v26`, `01-design-folded/02-shell-canvas-v16`

## Read first

- `AGENTS.md` (rules 3, 4, 8, 9, 10, 13, 18)
- `.agents/skills/design-brief/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md` (step 5.3 and 5.4)
- `docs/design/modules/02-analysis/brief.md`: Design line, walkthrough point 9, Artboards table, States, Decision log (the 2026-11-03 row is the model)
- `docs/design/modules/00-shell/brief.md`: Design line, Artboards table (S4l row), States › Loading, Decision log (the 2026-11-03 row is the model)
- `docs/design/03-artifacts.md`: rows "Titration Shell and Navigation" and "Titration Analysis", the dated notes at the end
- `.claude/workflow/features/conversation-order-and-scroll/brief.md`: decisions 1, 3, 4 and 5 (the text to carry)
- The feature `frame-scroll` (another branch, same day) adds its own Decision log rows about scrolling to both briefs; this ticket adds rows about the Question only and never writes about scrolling, so the two merge cleanly.

## Requirement

The repo documents say what the canvases now show.

`docs/design/modules/02-analysis/brief.md`:
- Design line: version 26, 31 artboards.
- Walkthrough: a new point after 9, "**Assistant: a Question before the Plan** (`Question-Waiting`, `Question-Answered`, `Question-Answered-Running`; decided 2026-11-05)", saying in plain words: a Question the Assistant asks outside a Plan is a card with its choices only while it waits, and it is then the last thing in the turn, the trace line reads "Waiting for your answer" and nothing spins; once answered it folds into the thread where it happened, the question as Assistant text and the answer as the person's line, with no label; the Plan card then follows as the newest card, and after Approve plan the card and its trace line close the turn with nothing settled under them; one trace line per turn, above, covers all work before the Plan. *Why:* issue #113 (the Plan drawn above an answered Question, and the Question kept as a framed card under the running Plan); Andy chose the fold over cards in order on the proposal canvas of 2026-11-05.
- Artboards table: rows A29 `Question-Waiting`, A30 `Question-Answered`, A31 `Question-Answered-Running` with one-line descriptions matching the frame titles of ticket 01.
- States: in "Waiting on the assistant" (or the row that describes the asking state), add the stand-alone case: the card is last, the trace reads "Waiting for your answer", the composer too.
- Decision log: a row `2026-11-05 | v5 | **A stand-alone Question folds into the Conversation** (canvas v26, conversation-order-and-scroll briefing, issue #113, proposal canvas folded the same week): …` carrying decisions 1, 3 and 4 of the feature brief in one paragraph, and naming the dropped alternatives in one sentence.

`docs/design/modules/00-shell/brief.md`:
- Design line: version 16.
- Artboards table: row S4m `Assistant-Question` with a one-line description matching the frame title of ticket 02.
- States: in the Assistant part of States (Loading, or the row that describes a question), one sentence: a Question answered outside a Plan reads as an exchange (the question as Assistant text, the answer as the person's line); a turn stopped before the answer reads "Stopped · not answered".
- Walkthrough: one sentence in the Assistant point referring to S4m.
- Decision log: a row `2026-11-05 | v16 | **A Question answered outside a Plan reads as an exchange** (conversation-order-and-scroll briefing, issue #113; the Analysis side is canvas v26): …` carrying the Shell side of decision 1 and decision 4.

`docs/design/03-artifacts.md`:
- Shell row: "20 artboards … v16"; Status "Published v16 (2026-11-05: `Assistant-Question`; v15 of 2026-11-03 added `Assistant-Trace`)". Keep the existing text of the cell, adding to it.
- Analysis row: "31 artboards from … v5"; Status "Published v26 (2026-11-05: `Question-Waiting`, `Question-Answered`, `Question-Answered-Running` in a new row; v25 of 2026-11-03 …)". Keep the existing text, adding to it.
- A dated note at the end: `2026-11-05: conversation-order-and-scroll folds the stand-alone Question into Analysis v26 and Shell v16 from the proposal canvas "Analysis · proposal 2026-11-05", which is deleted afterwards. No pending row is raised.`

## Acceptance

1. `grep -c "version 26, 31 artboards" docs/design/modules/02-analysis/brief.md` is `1`; the file contains `| A29 | \`Question-Waiting\``, `| A30 | \`Question-Answered\``, `| A31 | \`Question-Answered-Running\`` and a Decision log row starting `| 2026-11-05 | v5 |`.
2. `grep -c "version 16" docs/design/modules/00-shell/brief.md` is at least `1`; the file contains `| S4m | \`Assistant-Question\``, the text "Stopped · not answered", and a Decision log row starting `| 2026-11-05 | v16 |`.
3. `docs/design/03-artifacts.md` contains `Published v16 (2026-11-05`, `Published v26 (2026-11-05` and the dated note naming the proposal canvas.
4. The added lines of both briefs contain neither the word "chat" nor the string "Answered:" nor the word "scroll".

## Constraints

- English, plain words, AGENTS.md rule 9 vocabulary.
- Edit in place; no versioned copies of any document (rule 4).
- Copy the Decision log column format from the existing rows.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `docs/design/05-pending.md`: nothing is raised or closed by this feature.
- `apps/web/README.md`: ticket `02-question-in-order/02-answered-question-folds` updates it with the code.
- Scrolling (feature `frame-scroll`).

## Definition of done

- Acceptance 1–4 hold.
- `git diff --stat origin/main` in the worktree lists, under `docs/design/`, only the three documents and the mockup sources of tickets 01 and 02.
- Nothing committed; the report lists the files touched.
