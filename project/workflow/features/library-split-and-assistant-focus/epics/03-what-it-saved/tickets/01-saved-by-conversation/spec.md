# Ticket 01 · Titration: saved items of many conversations in one read

Feature: `library-split-and-assistant-focus` · Epic: `03-what-it-saved` · Size: M · Depends on: none

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/library-split-and-assistant-focus/brief.md`
- `.agents/skills/backend/SKILL.md`
- `AGENTS.md` rules 11, 12
- `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs` (l.152, 1244 `ListConversationAnalysesQuery`)
- `services/titration/Titration.Api/Reports/PageReportsEndpoints.cs` (l.64, 283)
- `CreatePageAnalysisHandler.cs`, `CreatePageReportHandler.cs`, migrations 036, 048, 050
- `Titration.Tests/Analyses/AnalysesEndpointTests.cs`, `Reports/PageReportsPersistenceTests.cs`

## Requirement

Two queries, named after the action catalog (`ListSavedByConversation`, `ListConversationsThatSaved`), each answering in one request for the caller's Organization:

- `GET /conversations/saved?ids=<id>&ids=<id>…` (up to one page of the Conversations list) → `{"items":[{"conversationId":"…","saved":[{"kind":"analysis"|"report","id":"…","name":"…","savedAt":"…"}]}]}`, one entry per id asked, `saved` ordered by `savedAt`, empty when nothing was saved.
- `GET /conversations/saved/ids` → `{"ids":["…"]}`, every conversation id of the Organization with at least one saved analysis or report (used by the filters). Only saved analyses count (a draft never saved does not), and deleted items do not. Use an index if the plan needs one (a migration).

## Acceptance

1. One request with three ids returns the items of each, and nothing for a conversation that saved nothing.
2. Items of another Organization never appear.
3. The ids-that-saved request returns exactly the conversations with at least one saved analysis or report.
4. Integration tests cover both and a deleted item.

## Constraints

- CQRS, one handler per query, validation at the edge (rule 11).
- Structured logs with counts, no names of patients (rule 12).
- Work in `/home/andres/Helios/titration/.claude/worktrees/library-split-and-assistant-focus` on `feat/library-split-and-assistant-focus`. Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The web app and the assistant service.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; tests that contradict the change are changed or deleted (AGENTS.md rule 20).
- The workspace's check and test commands from its README are green.
- Structured logs with ids, no protected health information, no secrets.
- No dead code, no commented-out code, no TODOs.
- Nothing committed; the report lists the files touched.
