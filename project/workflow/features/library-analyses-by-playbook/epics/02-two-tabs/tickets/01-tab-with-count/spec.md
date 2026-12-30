# Ticket 01 · A folder tab with its count

Feature: `library-analyses-by-playbook` · Epic: `02-two-tabs` · Size: S · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/11-library/library-analyses-by-playbook/brief.md`
- `docs/design/modules/11-library/brief.md`
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- `packages/ui/src/components/` (the folder tabs, when they are there), `packages/ui/src/components/tabs/`
- Board L1, `docs/design/mockups/conversation-first/project/Library-By-Playbook.dc.html`, and the rules `.px-libt`, `.px-group`, `.px-grouprow`, `.px-replink`, `.px-none`, `.px-tabs--lib` of `conversation-first.css`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/epics/02-tabs/tickets/01-folder-tabs/spec.md`, the component as its feature specified it

Where the repo's feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

The folder tabs of `@helios/ui` can show a count after the name of a tab: "Analyses 6", the count small and muted, as L1 draws it.

The folder tabs are made by the feature `playbook-studio-tabs`. Use that component, already in this worktree (the orchestrator brings it before this ticket starts; see "Notes for the run" in the feature brief). Never write a second one. If it is not in `packages/ui`, stop and report it.

- A tab may carry a count; without one it looks as before. A count of 0 is shown.
- The name a screen reader says for a tab holds the count: "Analyses 6".
- Two tabs with an icon and a count, in light and dark, are in Storybook.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A tab given a count shows it after its name; one without a count shows none.
2. A count of 0 is shown as 0.
3. Storybook has a story with two tabs, their icons and their counts.

## Constraints

- Colours from the theme only.
- What the studio uses does not change.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Using it in the app (ticket 02).

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @helios/ui check`, `test`, `build` and `fidelity -- --all` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
