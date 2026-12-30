# Ticket 02 · Briefs, registry, pending row and pictures

Feature: `assistant-options` · Epic: `01-design-fold` · Size: S · Depends on: `01-design-fold/01-boards-in-place`

## Read first

- `AGENTS.md` (rules 3, 5, 9, 10)
- `.agents/skills/design-brief/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md` (steps 5.3 and 5.4)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/brief.md` (every decision of the table)
- `docs/modules/02-analysis/assistant-options/brief.md`
- `docs/design/modules/02-analysis/brief.md` (items 20 to 23, "Not drawn", Decision log)
- `docs/design/03-artifacts.md` (row "Titration · conversation first")
- `docs/design/05-pending.md` (format, rows 323 to 325)
- `docs/design/mockups/reference_shots.py`

## Requirement

Bring the documents in line with the boards of the previous ticket.

- Feature brief `docs/modules/02-analysis/assistant-options/brief.md`: Outcome, Design sources (A20 and the two new boards with their pictures under `reference/`), Scope, Behaviour, States, Scenarios, Acceptance and Design gaps rewritten to the decisions of the workflow brief: options inside the analysis at the place they will go; no band under the version line and no Back to the analysis; Cancel; nothing ticked at first, "Add the chosen" disabled with none, "Add the 1 chosen" with one; 2 to 6 options; an answer in words; the answered line of today; the panel opens on the latest version and scrolls to the block; each option checked before it is shown; only calculations the analysis has; the rule that a version changes with the page or a calculation, never with data. Gaps that a decision closed leave the list. `Status:` stays `planned (feat/assistant-options)`.
- Module brief `docs/design/modules/02-analysis/brief.md`: the walkthrough items on options and the "Not drawn" paragraph updated in place, and one Decision log row dated 2026-12-14 with the list of decisions and the name of what was dropped (the band and Back to the analysis).
- `docs/design/03-artifacts.md`: the canvas row names the next version with the count of boards and, dated 2026-12-14, one line on what changed.
- `docs/design/05-pending.md`: row 326, raised "2026-12-14, /analyze assistant-options", Analysis, open: A20 was drawn with the period in the foot line ("Drawn with your data, Q3 2026."); the product says "Drawn with your data." because the period is a choice inside the page; open whether the period can be named.
- Pictures: run `docs/design/mockups/reference_shots.py assistant-options` so that `docs/modules/02-analysis/assistant-options/reference/` holds one picture per board the brief names. When Playwright's Chromium is missing, install it with `uv run --with playwright playwright install chromium` and run the script with `uv run --with playwright python -X utf8`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The feature brief does not contain "Back to the analysis" outside a sentence that says it was dropped, and contains "Cancel", "Add the 1 chosen" and "Add the chosen".
2. The feature brief links `reference/Options.png`, `reference/Options-Chosen.png` and `reference/Options-Cancelled.png`, and the three files exist and are newer than the boards.
3. The module brief has a Decision log row dated 2026-12-14 that names Cancel.
4. `docs/design/05-pending.md` ends with row 326 in the file's format.
5. `docs/design/03-artifacts.md` names 2026-12-14 in the row of the conversation-first canvas.

## Constraints

- English, plain words, vocabulary of rule 9.
- One place for each thing (rule 3): the briefs link, they do not repeat each other.
- Only the pictures of this feature are regenerated.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The briefs of `assistant-more-options` and `assistant-options-non-chart`.
- `ROADMAP.md` (the committer moves it when the pull request opens).
- Publishing the canvas.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `python3 -I docs/design/mockups/check_dc.py` is clean on the regenerated boards.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
