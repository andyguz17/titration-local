# Ticket 04 · Deleting a conversation deletes its analyses

Feature: `analysis-artifact` · Epic: `05-panel` · Size: S · Depends on: `05-panel/01-panel-open-close`

## Read first

- `docs/modules/02-analysis/analysis-artifact/brief.md` (the feature)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (the contracts of this ticket come from it)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0033-conversations-list-rename-delete.md`
- `services/assistant/src/conversation/delete-conversations/` (controller, handler, request) and `infrastructure/titration-document-library.ts` (the one place the Assistant service calls titration directly, and how it is configured)
- `docs/design/mockups/conversation-first/project/Conversations-Delete-Failed.dc.html` (what the person sees when a delete does not work)

## Requirement

Use case: **DeleteConversations** (extended).

When conversations are deleted, their page analyses are deleted first: the Assistant service calls titration's `POST /analyses/pages/delete-by-conversation` with the ids and the caller's identity, and only then deletes the conversations. If titration cannot be reached or refuses, nothing is deleted and the request fails the way a failed delete already does, so the Conversations page shows its "Delete did not work" state.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a conversation with a page analysis, when the conversation is deleted, then the answer is 204 and `GET /analyses/{id}` of that analysis answers 404.
2. Given two conversations deleted in one request, then the analyses of both are gone and those of a third conversation are still there.
3. Given titration does not answer, then the delete fails, the conversations are still listed, and the analyses are still there.

## Constraints

- The call carries the Organization and the person of the request; titration scopes it.
- No analysis outlives its conversation because of an order of steps: analyses first, conversations second.
- Log the conversation ids and the count removed; nothing else.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deleting a single analysis from the panel (pending row 213, More).
- Block analyses: they do not belong to a conversation.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
