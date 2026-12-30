# Ticket 02 · The Library and the links go by id

Feature: `playbook-edit-installed` · Epic: `03-origin-by-id` · Size: S · Depends on: `03-origin-by-id/01-origin-keeps-the-playbook-id`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-edit-installed/brief.md`, "Decisions of 2026-12-16" first
- `.agents/skills/ui/SKILL.md`; `docs/modules/11-library/library-analyses-by-playbook/brief.md`; `docs/modules/02-analysis/saved-analysis-origin-and-name/brief.md`
- `apps/web/src/pages/library/libraryRows.ts`, `LibraryAnalysesTable.tsx`, `LibraryTable.tsx`, `apps/web/src/stores/library-list.ts` (what is folded), `apps/web/src/pages/conversation/savedSubtitle.tsx` (`PlaybookLink`), `apps/web/src/shell/href.ts`
- Tests: `apps/web/src/pages/library/LibraryGroups.test.tsx`, `LibraryPage.test.tsx`, `apps/web/src/shell/ConversationAnalysisPanel.test.tsx`

Paths and names were read on `origin/main` on 2026-12-16, before #644 was merged; where #644 moved something, follow what is there now.

## Requirement

- The Library puts an analysis in its group, and remembers what is folded, by the playbook's id. Two playbooks with the same name are two groups.
- In the header of a saved analysis, the playbook's name links to that playbook on Playbooks, not to the page. The words stay.
- The two feature briefs that say a group is the stored name and that the link goes to the page say what is true now.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After a rename, the Library shows one group with the new name and all its analyses; folding it hides only them.
2. The header of a saved analysis shows the new name, and pressing it opens that playbook.

## Constraints

- No change in how the Library or the header looks.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- A link on the heading of a group, and landing on a group from an address.

## Definition of done

- Tests guard the new rules; none pins looks or copy alone. Tests that pinned the old behaviour are changed or removed here and listed in the report with the reason.
- `pnpm --filter @helios/ui check`, `test`, `build` (when `packages/ui` changed) and `pnpm --filter @titration/web check`, `test` are green.
- READMEs and doc comments that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
