# Ticket 02 · No save and no report inside a playbook

Feature: `playbook-studio-tabs` · Epic: `04-nothing-for-the-library` · Size: M · Depends on: `04-nothing-for-the-library/01-starts-from-a-copy`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio-tabs/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-studio-tabs/brief.md`
- Issue #602; ADR 0043; `.agents/skills/backend/SKILL.md`
- `services/titration/Titration.Application/Analyses/SaveAnalysisToLibrary/SaveAnalysisToLibraryHandler.cs`, `services/titration/Titration.Application/Reports/CreatePageReport/CreatePageReportHandler.cs`, `PageAnalysisRejections.cs`, `Reports/Pages/PageReportRejections.cs`
- `services/mcp/Titration/PageAnalysisVersionTools.cs`, `PageReportTools.cs`, `services/mcp/Results/`
- `apps/web/src/pages/conversation/AnalysisPanel.tsx`; test `apps/web/src/shell/ConversationCreateReport.test.tsx`

Where the feature brief and this ticket differ, this ticket carries the later decision of 2026-12-15.

## Requirement

An analysis inside a playbook is the playbook's, not the person's work.

- `PUT /analyses/{id}/library` and `POST /reports/pages` refuse it with 409 and the code `analysis-in-playbook`, with a plain message: an analysis inside a playbook is not saved to the Library; people make their own from the playbook once it is installed. It holds while the analysis is in a playbook, published or not, and ends when it is no longer in one.
- The tools of the Assistant give that refusal back as a result it can explain (`"saved": false` or `"created": false` with the reason), not as a failure. The rule lives in the service, never in a sentence of a skill.
- In the studio nothing offers Save to Library, Export PDF or Create report. What decides is whether the analysis is in the playbook: the person's original, opened on its own, keeps all three.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Saving an analysis of a playbook is 409 `analysis-in-playbook`, and it is not in the Library.
2. A report from it is refused with the same code, before any other reason.
3. The original can still be saved and reported.
4. The studio has none of the three controls.
5. Asked in the studio, the Assistant saves nothing and makes no report.

## Constraints

- The refusal is logged with ids only.
- Never tell the Assistant in a skill what it cannot do.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Saving an analysis made from an installed playbook: it works as today.

## Definition of done

- Tests for the new rule pass; tests that pinned the old behaviour are changed or removed in this ticket and listed in the report with the reason.
- `pnpm --filter @titration/titration check` and `test` are green; `pnpm --filter @titration/mcp check` and `pnpm --filter @titration/web check` are green when the contract moved. `pnpm --filter @titration/mcp test` and `pnpm --filter @titration/web test` are green.
- READMEs that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
