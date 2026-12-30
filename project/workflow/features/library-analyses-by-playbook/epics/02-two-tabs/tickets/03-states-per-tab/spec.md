# Ticket 03 · The states of each tab

Feature: `library-analyses-by-playbook` · Epic: `02-two-tabs` · Size: S · Depends on: `02-two-tabs/02-page-in-two-tabs`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/11-library/library-analyses-by-playbook/brief.md`
- `docs/design/modules/11-library/brief.md`
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- Boards L4 to L7 and `Library-Reports-Empty` in `docs/design/mockups/conversation-first/project/`
- `apps/web/src/pages/library/` (page, table, states and their tests), `apps/web/src/stores/library-list.ts`, `apps/web/src/services/analyses/index.ts` (`listLibrary`)

Where the repo's feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

Each tab has its own states inside its panel; head, tabs and search stay.

| State | Analyses | Reports |
|---|---|---|
| Nothing saved | "Nothing saved yet" / "An analysis is listed here once you save it to the Library from its conversation." | "No reports yet" / "A report is listed here once you make one from a saved analysis." |
| Search with no match in this tab | "No analysis matches this search" / "Nothing saved has “<search>” in its name, its playbook or its owner." / Clear search | "No report matches this search" / the same sentence / Clear search |
| First read | Skeleton with the column names of the tab, no counts | The same |
| Could not be read | "The Library could not be loaded" / "Something went wrong while reading the list." / Try again; no counts | The same |

A search that matches only in the other tab shows the no-match state here while the count of the other tab says how many it found.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Each state reads as in the table.
2. Clear search empties the field and the list comes back.
3. Try again reads the list again.

## Constraints

- The skeleton has no second line under a name in Analyses.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- New states or copy beyond the table.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
