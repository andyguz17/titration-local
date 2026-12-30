# Ticket 02 · Briefs that say the origin is not recorded

Feature: `saved-analysis-origin-and-name` · Epic: `02-origin-in-header` · Size: S · Depends on: none

## Read first

- `docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md` (the feature brief; Behaviour, States, Acceptance)
- `/home/andres/Helios/titration/.claude/workflow/features/saved-analysis-origin-and-name/brief.md`, "Decisions from the briefing"
- `AGENTS.md` (rules 1, 13, 19)
- `.agents/skills/design-brief/SKILL.md`
- `docs/modules/11-library/library-page/brief.md` line 58, `docs/modules/12-playbooks/playbook-install-and-use/brief.md` line 67
- `docs/decisions/0038-playbooks-as-files-in-titration.md` point 9

## Requirement

Two built briefs state what is no longer true: `library-page` says where an analysis came from "is not recorded", and `playbook-install-and-use` says "The version of the playbook is not recorded yet". Since ADR 0038, point 9, titration writes the origin kind, the playbook's name and its version on the copy. Make both sentences say what is stored, in the present tense, with the reference to ADR 0038.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Neither brief says the origin or the playbook's version is not recorded.
2. Both name ADR 0038 where they speak of the stored origin.

## Constraints

- Present tense, no history of what the brief used to say.
- Only those two sentences change.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Organization, Library, playbook.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any other brief, any code.

## Definition of done

- Nothing committed; the report lists the files touched.
