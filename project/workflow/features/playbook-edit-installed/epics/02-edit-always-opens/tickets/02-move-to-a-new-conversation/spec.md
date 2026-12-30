# Ticket 02 · Move a published playbook to another conversation

Feature: `playbook-edit-installed` · Epic: `02-edit-always-opens` · Size: M · Depends on: `02-edit-always-opens/01-deleting-a-conversation-keeps-the-playbook`

## Read first

- `AGENTS.md` (rules 1, 2, 3, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-edit-installed/brief.md` ("Decisions from the briefing" and "Settled by logic" bind this ticket)
- `docs/modules/12-playbooks/playbook-edit-installed/brief.md`, "Decisions of 2026-12-16" first
- `.agents/skills/backend/SKILL.md`; `services/titration/README.md` (the routes of `/playbook-drafts`)
- `services/titration/Titration.Api/Playbooks/PlaybookDraftsEndpoints.cs`; `services/titration/Titration.Application/Playbooks/Drafts/` (`ConversationDraftPieces.cs`, `AddPlaybookPiece/`, `DraftAnalysisCopies.cs`: what reads the draft's conversation)
- `services/titration/Titration.Infrastructure/Playbooks/NpgsqlPlaybookDraftReader.cs`, `NpgsqlPlaybookDraftWriter.cs`; `services/titration/Titration.Infrastructure/Analyses/Pages/NpgsqlPageAnalysisReader.cs` (`MadeForPlaybook`)
- `services/assistant/src/conversation/infrastructure/playbook-draft-reader.ts` (reads the draft by conversation; no change expected)

Paths and names were read on `origin/main` on 2026-12-16, before #644 was merged; where #644 moved something, follow what is there now.

## Requirement

`PUT /playbook-drafts/{id}/conversation` (`MovePlaybookToConversation`), body `{ "conversationId": "<id>" }`, makes that conversation the one the playbook is edited in, and answers 200 with the draft.

- The analyses the playbook holds, and the ones its changes hold, move with it: what can be done to them from the conversation the playbook was made in can be done from the new one, they are still marked as made for a playbook, and deleting either conversation later keeps them.
- `GET /playbooks/{id}` and `GET /conversations/{conversationId}/playbook-draft` answer with the new conversation from then on; the old one no longer holds a playbook.
- It is not a change of the playbook: nothing is added to its changes and no version is made.
- Moving it to the conversation it already has answers 200 and changes nothing.
- 400 `invalid_body` without a conversation id; 404 `draft_not_found`; 409 `not_published` for a playbook never published; 409 `draft_exists` when that conversation holds another playbook, also when two requests race.

## Acceptance

Observable statements; the validator checks them from the outside.

1. After the move, the new conversation answers with the playbook and the old one with 404.
2. The playbook's detail names the new conversation.
3. An analysis made in the new conversation becomes part of the playbook.
4. The four refusals answer as written.
5. The list of changes is the same before and after.

## Constraints

- titration does not know which conversations exist; it does not check it.
- Describe the route in the OpenAPI text and in `services/titration/README.md`.
- Vocabulary of AGENTS.md rule 9. Copy exactly as quoted here.
- Follow the existing structure of the workspace; no new pattern or dependency without stating it in the report.

## Out of scope

- The web (next ticket). An MCP tool: the Assistant does not move playbooks.
- A history of conversations (#652).

## Definition of done

- Tests guard the new rules; none pins looks or copy alone. Tests that pinned the old behaviour are changed or removed here and listed in the report with the reason.
- The titration build and `services/titration/Titration.Tests` are green, and `pnpm --filter @titration/web check` and `test` too when a contract changed.
- READMEs and doc comments that describe what changed stay true. No dead code, no commented-out code, no TODOs.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
