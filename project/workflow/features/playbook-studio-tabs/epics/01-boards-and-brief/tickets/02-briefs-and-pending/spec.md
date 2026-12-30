# Ticket 02 · Briefs and registry

Feature: `playbook-studio-tabs` · Epic: `01-boards-and-brief` · Size: S · Depends on: `01-boards-and-brief/01-boards`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- `docs/design/modules/12-playbooks/brief.md`
- `docs/modules/12-playbooks/` briefs `playbook-publish-asks`, `playbook-studio-topic-tabs`, `playbook-edit-installed`, `playbook-copy-native`, and `docs/modules/00-shell/loader-always-centred/brief.md`
- `docs/design/05-pending.md` rows 303, 305, 307, 344 to 346; `docs/design/03-artifacts.md`, the row of "Titration · conversation first"
- `.agents/skills/design-brief/SKILL.md`

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

Edit in place; no copies (rule 4).

1. `docs/design/modules/12-playbooks/brief.md`: next version, one Decision log row dated 2026-12-15 with the three decisions and their reason; points 5, 6, 25 and 26, "Patterns fixed here" and "Artboards" brought in line. A copy of a playbook is a new playbook that starts at its own 1.0.0.
2. `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`: scope, behaviour, scenarios S2, S3 and S4, acceptance, design sources (the three new boards) and design gaps say what was decided; the version line follows the board's order; the gaps that are settled go. Re-render its pictures under `reference/` with `docs/design/mockups/reference_shots.py playbook-studio-tabs`, plus the three new boards.
3. The sibling briefs listed above: every "Version N" of a playbook, "its next version" and "Version N of the playbook" becomes the single number. Change only those sentences.
4. `docs/design/03-artifacts.md`: the count of artboards and a changelog entry for the next canvas version, ending "publishing this version to the canvas is owed".

## Acceptance

Observable statements; the validator checks them from the outside.

1. The module brief has one Decision log row dated 2026-12-15 that names the single number, "N more" and the copy.
2. No feature brief under `docs/modules/12-playbooks/` nor the loader's says that a playbook counts its changes as versions.
3. The feature brief names the three new boards and shows their pictures.
4. The registry says the new count and that publishing is owed.

## Constraints

- Rule 5: pictures only those rendered from a board.
- Do not touch `ROADMAP.md`.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- ADRs: the amendment of ADR 0038 is written with the code in epics 03 and 04.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- Every link in the touched briefs resolves.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
