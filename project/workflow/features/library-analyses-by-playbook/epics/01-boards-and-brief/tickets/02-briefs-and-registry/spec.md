# Ticket 02 · Briefs and registry

Feature: `library-analyses-by-playbook` · Epic: `01-boards-and-brief` · Size: S · Depends on: `01-boards-and-brief/01-boards`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/11-library/library-analyses-by-playbook/brief.md`
- `docs/design/modules/11-library/brief.md`
- `docs/modules/11-library/README.md`, `docs/modules/11-library/library-reports-tab/brief.md`
- `docs/design/05-pending.md` rows 213, 214, 236, 284, 334 and the rows this feature added; `docs/design/03-artifacts.md`, the row "Titration · conversation first"
- `.agents/skills/design-brief/SKILL.md`, `docs/design/mockups/reference_shots.py`

Where the repo's feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

Edit in place; no copies (rule 4).

1. `docs/design/modules/11-library/brief.md`: next version, one Decision log row dated 2026-12-15 with the decisions of the feature brief and their reason; "Walkthrough and why", "Artboards" (L4 to L7 redrawn, L8 to L10 new), "States" and "Open items" brought in line.
2. `docs/modules/11-library/library-analyses-by-playbook/brief.md`: behaviour, states, design sources, acceptance and design gaps say what was decided; the settled gaps go. Render `reference/` with `reference_shots.py library-analyses-by-playbook`, the new boards included.
3. `docs/modules/11-library/library-reports-tab/brief.md`: what it finds built (the tab, today's table in it, the link of a count that opens the tab with every report) and what it still owns.
4. `docs/modules/11-library/README.md`: the outcome of `library-page` no longer promises the filter, the Status column and the order as they were.
5. `05-pending.md`: row 284 says By date is decided and drawn. `03-artifacts.md`: the count of artboards and a changelog entry for the next canvas version, ending "publishing this version to the canvas is owed".

## Acceptance

Observable statements; the validator checks them from the outside.

1. The module brief has a Decision log row dated 2026-12-15 that names By date and the Reports tab.
2. The feature brief names the three new boards and shows their pictures.
3. Row 284 no longer says that By date chosen is not drawn.
4. The registry says the new count and that publishing is owed.

## Constraints

- Rule 5: pictures only those rendered from a board.
- Do not touch `ROADMAP.md`.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- ADRs: nothing here changes one.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- Every link in the touched briefs resolves.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
