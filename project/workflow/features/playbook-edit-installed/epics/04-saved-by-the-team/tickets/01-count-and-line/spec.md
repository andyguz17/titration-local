# Ticket 01 · The count and the line

Feature: `playbook-edit-installed` · Epic: `04-saved-by-the-team` · Size: M · Depends on: `01-edit-and-remove/01-head-controls`, `03-origin-by-id/01-origin-keeps-the-playbook-id`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-edit-installed/brief.md`, "Decisions of 2026-12-16" first
- Board P29; `.agents/skills/ui/SKILL.md`, `.agents/skills/backend/SKILL.md`; `services/titration/README.md` (`GET /playbooks/{id}`)
- `services/titration/Titration.Application/Playbooks/PlaybookDtos.cs` and the handler of `GetPlaybook`; `services/titration/Titration.Infrastructure/Analyses/Pages/NpgsqlLibraryReader.cs` (what counts as saved)
- `apps/web/src/pages/playbooks/PlaybookDetail.tsx` (the section "Analyses"), `apps/web/src/stores/playbooks.ts`, `apps/web/src/stores/playbooks.fixture.ts`
- Tests: `services/titration/Titration.Tests/Playbooks/PlaybooksOpenApiTests.cs`, `PlaybookCatalogEndpointTests.cs`, `apps/web/src/shell/PlaybooksPage.test.tsx`

Paths and names were read on `origin/main` on 2026-12-16, before #644 was merged; where #644 moved something, follow what is there now.

## Requirement

`GET /playbooks/{id}` answers `savedAnalyses`: how many analyses of the Library of the Organization started from that playbook, by its id, from any of its versions, whoever saved them. It is the count of its group in the Library. Analyses not saved, and the ones the playbook itself holds, do not count.

In the detail of a playbook made here, installed or not, inside the section "Analyses" and under the last one, one quiet line:

- two or more: "Your team saved 2 analyses that started from this playbook." and the link "See them in the Library"
- one: "Your team saved 1 analysis that started from this playbook." and the link "See it in the Library"
- none: no line

The link opens the Library. The count is right every time the person comes back to the page.

## Acceptance

Observable statements; the validator checks them from the outside.

1. With two saved and one not saved, the line says 2.
2. With one saved, the singular; with none, no line.
3. The link opens the Library.
4. After a rename and Publish the count is the same.
5. A Helios playbook shows no line. No saved analysis is listed on Playbooks.

## Constraints

- The count is read in one query, scoped to the Organization.
- The line uses the quiet text and the link the library of components has. No custom CSS.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- The count in the rows of the list. Landing on the playbook's group in the Library.

## Definition of done

- Tests guard the new rules; none pins looks or copy alone. Tests that pinned the old behaviour are changed or removed here and listed in the report with the reason.
- The titration build and `services/titration/Titration.Tests` are green, and `pnpm --filter @titration/web check` and `test` too when a contract changed.
- `pnpm --filter @helios/ui check`, `test`, `build` (when `packages/ui` changed) and `pnpm --filter @titration/web check`, `test` are green.
- READMEs and doc comments that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
