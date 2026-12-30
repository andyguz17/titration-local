# Ticket 01 · Deleting a conversation keeps a published playbook whole

Feature: `playbook-edit-installed` · Epic: `02-edit-always-opens` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-edit-installed/brief.md`, "Decisions of 2026-12-16" first
- `.agents/skills/backend/SKILL.md`; `services/titration/README.md` (`delete-by-conversation` of drafts and of page analyses); ADR 0038, amendments of 2026-12-09 and 2026-12-15
- `services/titration/Titration.Infrastructure/Analyses/Pages/NpgsqlPageAnalysisWriter.cs` (the delete by conversation), `services/titration/Titration.Infrastructure/Playbooks/NpgsqlPlaybookDraftWriter.cs` (the delete by conversation and its `forgotten` part)
- `services/assistant/src/conversation/infrastructure/titration-conversation-analyses.ts` (calls both routes)
- Tests: `PlaybookDraftsPersistenceTests.cs`, `PlaybookDraftChangesTests.cs`, `PageAnalysesPersistenceTests.cs`, `DeleteSavedAnalysisQueriesTests.cs`

Paths and names were read on `origin/main` on 2026-12-16, before #644 was merged; where #644 moved something, follow what is there now.

## Requirement

Today, deleting the conversation a published playbook was made in also deletes the analyses the playbook holds and the list of its changes; only the published files survive, so the studio would open with nothing to edit.

Deleting a conversation leaves a published playbook whole: its analyses with their pages, calculations and versions; the analyses its listed changes hold, so continuing from an earlier change still works; the list of its changes; its changes not published, its Guide and its versions.

Everything else is deleted as today: a playbook never published goes with its conversation, with its analyses and its changes; so do the analyses of the conversation that are neither saved nor held by a published playbook. The order in which the two routes are called must not matter.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After the conversation is deleted, a published playbook still answers with every analysis, and their pages can be read.
2. Its changes not published are still listed, and it can still be published.
3. A playbook never published is deleted with its conversation.
4. An unsaved analysis of that conversation that no published playbook holds is deleted.

## Constraints

- The rule lives in titration; the assistant keeps calling the same two routes.
- Every statement is scoped to the Organization.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- Moving the playbook to another conversation (next ticket).
- Data stored before this change.

## Definition of done

- Tests guard the new rules; none pins looks or copy alone. Tests that pinned the old behaviour are changed or removed here and listed in the report with the reason.
- The titration build and `services/titration/Titration.Tests` are green, and `pnpm --filter @titration/web check` and `test` too when a contract changed.
- READMEs and doc comments that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
