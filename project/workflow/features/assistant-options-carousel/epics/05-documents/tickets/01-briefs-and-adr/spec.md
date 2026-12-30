# Ticket 01 · The earlier briefs and their pictures

Feature: `assistant-options-carousel` · Epic: `05-documents` · Size: S · Depends on: `04-more-options/02-box-leaves-and-returns`, `03-full-size/01-eye-full-size`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20, 21)
- `docs/modules/02-analysis/assistant-options-carousel/brief.md` (the decided behaviour; every text the product draws is under Behaviour)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-carousel/brief.md` (decisions table)
- `.agents/skills/design-brief/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`
- `docs/modules/02-analysis/assistant-options/brief.md`, `assistant-more-options/brief.md`, `assistant-options-non-chart/brief.md` (each has a note dated 2026-12-21 under its header)
- `docs/modules/02-analysis/README.md`, `docs/design/mockups/reference_shots.py`
- `docs/design/05-pending.md` rows 323, 326 and 371

## Requirement

The documents follow the product (AGENTS.md rules 3, 4 and 13).

- The three earlier briefs are amended in place: where they describe the block inside the analysis, the two columns, the pages and dots, the line of what is chosen, "Add these N + M chosen" and the field "None of these?" with its button, they say what the product does now in one or two sentences and point to the brief of this feature for the rules. Their Design sources name the boards as they are (A33 is `Options-Not-Possible`); the note dated 2026-12-21 under each header is replaced by one line that says the brief was amended by this feature. What they decided that still holds (when options are offered, the check of each option, never a repeat, new calculations, only new things) stays as it is.
- Their reference pictures are rendered again from the boards with `reference_shots.py`; the picture of the retired board `Options-More-First` is deleted with its mention.
- The brief of this feature: `Status:` reads `built`, the line of `QuestionBox` under "Components from `@helios/ui`" says what `question-box` exposes now, and any sentence the built product contradicts is corrected.
- The row of this feature in `docs/modules/02-analysis/README.md` reads `built`.
- Pending rows of `docs/design/05-pending.md` that this feature settles are closed with the date and where they landed; row 371 stays open.

## Acceptance

Observable statements; the validator checks them from the outside.

1. None of the three earlier briefs contains "None of these?", "two columns", "Add these" or "page dots" as a description of what the product does today.
2. Each of the three earlier briefs names `assistant-options-carousel`.
3. `docs/modules/02-analysis/assistant-more-options/reference/Options-More-First.png` does not exist and no brief names it.
4. `python3 -I docs/design/mockups/check_dc.py docs/design/mockups/conversation-first` reports no board with a problem.
5. The brief of this feature and its row in the module README read `built`.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"). Every text the person reads is the one the feature brief gives, word for word.
- The boards are followed strictly for layout, controls, states and the texts the product draws; the drawings, the names of the options and the Assistant's sentences on them are examples (rule 21). Never style, force or test the inside of a drawing.
- No test of looks: no assertion on colours, borders, shadows or class names.
- No mocked data, no examples and no magic strings in product code; reuse what exists.
- No timer or threshold to hide a loader.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- No versioned copy of a document; edit in place.

## Out of scope

- The roadmap: the committer moves the feature to Shipped when it opens the pull request.
- Any board: none changes here.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
