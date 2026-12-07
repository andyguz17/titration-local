# Ticket 02 · The quoted passage part in the library

Feature: `tasks-page` · Epic: `03-task-detail` · Size: M · Depends on: none

Worktree: `/home/andres/Helios/titration/.claude/worktrees/tasks-page` (branch `feat/tasks-page`). Paths below are relative to it.

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`
- `docs/modules/07-tasks/tasks-page/brief.md` ("Components from `@helios/ui`": the gap)
- `docs/design/mockups/conversation-first/project/Tasks.dc.html` (the section "Where it comes from") and the `cv-quote` and source-line rules of `docs/design/mockups/conversation-first/project/conversation-first.css`
- `packages/ui/README.md` (how a part is added: folder, story, test, fixture, fidelity, export)
- `docs/decisions/0012-*.md`
- `packages/ui/src/components/list-detail/list-detail.tsx` (`ListDetailReference*`) and `list-detail.stories.tsx`
- `docs/design/mockups/design-system/components/`

## Requirement

`@helios/ui` gains the part the artboard draws under "Where it comes from": a block quote; under it one line with an icon, the name of the thing in bold and a small text beside it; and one action at the end of that line. It is exported as a family named `ListDetailPassage` (`ListDetailPassage`, `ListDetailPassageQuote`, `ListDetailPassageSource`, `ListDetailPassageMeta`, `ListDetailPassageOpen`), beside `ListDetailReference`, and documented in the design system as the component `Passage` with a preview built from the artboard's rules. Two stories, named exactly "Passage report" (the artboard's sample: the quote "Oncology (24.8%) and Hospital Medicine (21.3%) have the highest share of discharges with a pending test.", the name "Laboratory Stewardship: Q3 2026 Executive Briefing", the small text "Report · Findings · version 1.0.0", the action "Open at this passage") and "Passage long quote" (a quote of 500 characters, which wraps).

## Acceptance

Observable statements; the validator checks them from the outside.

1. The catalog lists the stories "Passage report" and "Passage long quote".
2. "Passage report" shows the quote inside a `blockquote`, the name, the small text and a button "Open at this passage" that is reachable with the keyboard and shows the focus ring.
3. "Passage long quote" wraps: nothing overflows the part's width.
4. Both render in the dark theme.
5. `pnpm --filter @helios/ui fidelity -- Passage` passes in light against the design-system preview.

## Constraints

- Do not change `ListDetailReference`; the page keeps using it for a reference without a quote.
- Dark is not drawn (pending row 211): the dark story follows `packages/ui/README.md` for where the design is silent.
- Tokens only; the button is the library's button, not a new one.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Using the part on the Tasks page (next ticket).
- Marking a passage inside a report.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
