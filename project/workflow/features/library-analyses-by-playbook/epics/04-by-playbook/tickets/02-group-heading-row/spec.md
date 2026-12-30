# Ticket 02 · A heading row that folds its group

Feature: `library-analyses-by-playbook` · Epic: `04-by-playbook` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/11-library/library-analyses-by-playbook/brief.md`
- `docs/design/modules/11-library/brief.md`
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- Board L1, `docs/design/mockups/conversation-first/project/Library-By-Playbook.dc.html`, and the rules `.px-libt`, `.px-group`, `.px-grouprow`, `.px-replink`, `.px-none`, `.px-tabs--lib` of `conversation-first.css`
- Board L9, `docs/design/mockups/conversation-first/project/Library-Folded.dc.html`
- `packages/ui/src/components/table/table.tsx` (density `library`, `TableVirtualBody`), `table-name.tsx`

Where the repo's feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

The table of `@helios/ui` can draw the heading row of a group, as L1 and L9 draw it.

- One row across every column with a line under it: the control that folds, an icon, the name in strong text, then a muted note. It knows nothing about playbooks.
- The control is a button with the name "Fold <name>" or "Unfold <name>", says whether the group is open (`aria-expanded`), and its chevron points down when open and right when folded. Enter and Space work it.
- The caller owns which groups are folded.
- It works inside the virtual body of the table, where a heading and a row have different heights.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The heading spans the table, with icon, name and note.
2. The control reports the press, says open or folded and turns its chevron.
3. Inside a virtual body of 200 rows, headings and rows do not overlap.
4. Storybook shows open, folded, a long name, light and dark.

## Constraints

- Colours from the theme only.
- Tables without groups do not change.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Using it in the app (ticket 03).
- Nested groups, selection.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @helios/ui check`, `test`, `build` and `fidelity -- --all` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
