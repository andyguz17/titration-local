# Ticket 01 · The Library in the order of its groups

Feature: `library-analyses-by-playbook` · Epic: `04-by-playbook` · Size: M · Depends on: `03-a-column-per-fact/01-report-count`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/library-analyses-by-playbook/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/11-library/library-analyses-by-playbook/brief.md`
- `docs/design/modules/11-library/brief.md`
- `.agents/skills/backend/SKILL.md`, `services/titration/README.md`, `docs/decisions/0015-openapi-contract-titration-web.md`
- `services/titration/Titration.Api/Analyses/LibraryEndpoints.cs`, `services/titration/Titration.Application/Analyses/ListLibrary/`, `services/titration/Titration.Application/Analyses/Pages/LibraryListDto.cs`, `services/titration/Titration.Infrastructure/Analyses/Pages/NpgsqlLibraryReader.cs`
- `services/titration/Titration.Tests/Analyses/ListLibraryTests.cs`, `ListLibraryHandlerTests.cs`, `services/titration/Titration.Tests/Reports/LibraryReportsTests.cs`
- `services/titration/Titration.Domain/Analyses/Pages/AnalysisOrigin.cs`

Where the repo's feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

`ListLibrary` (`GET /library`) can answer the analyses by the playbook they started from.

- A new parameter `order`: `date` (or absent) is today's order; `playbook` is only for `kind=analysis`. Anything else, and `playbook` with another kind, answers 400 `library-order-invalid`.
- With `playbook`, a group is the playbook's stored name, whatever its version and whether or not it is still installed. Groups come by their newest update, newest first; the analyses with no playbook are always the last group. Inside a group the newest update is first.
- The answer has `groups`, in that order: `[{ playbook, count }]`, `playbook` null for the last one, `count` over the whole result and not the page. Groups follow the search: one with no match is absent. With `date`, `groups` is null.
- Paging works across groups with `cursor` and `limit`: every analysis comes once, a group may continue on the next page. A cursor of one order used with the other answers 400 `library-cursor-invalid`.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The order of items and groups is as described, with no playbook last even when it holds the newest update.
2. Reading with `limit=2` to the end gives the same analyses in the same order as one read.
3. An uninstalled playbook keeps its group.
4. The two errors answer as described.

## Constraints

- Without `order` the answer is as before, but for `groups` null: the Assistant's tool keeps its order.
- Organization-scoped; the search matches what it matches today.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- The page (ticket 03).
- Storing a playbook id on an analysis.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @titration/titration test` and `pnpm --filter @titration/mcp test` are green; the web types are regenerated and `pnpm --filter @titration/web check` is green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
