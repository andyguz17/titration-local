# Ticket 01 · The web's client for the new list

Feature: `conversations-page` · Epic: `02-page` · Size: M · Depends on: `01-assistant-contract/02-list`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` ("The contract", decisions 3, 12, 13)
- `AGENTS.md` (rules 1, 2, 8, 9, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0018-assistant-contract.md` and the amendment written by ticket `01-assistant-contract/01-decision-record`
- `docs/decisions/0013-web-app-architecture.md`
- `apps/web/src/services/assistant/assistant.contract.ts` (`ConversationSummary`), `apps/web/src/services/assistant/index.ts` (`listConversations`), `apps/web/src/services/assistant/index.test.ts`
- `apps/web/src/stores/assistant.ts` (`loadConversations`), `apps/web/src/stores/assistant.types.ts`, `apps/web/src/stores/assistant.persist.ts`
- Every consumer of the list: `apps/web/src/shell/RecentConversations.tsx`, `apps/web/src/shell/AllConversations.tsx`, `apps/web/src/shell/AssistantDock.tsx`, `apps/web/src/pages/tasks/TasksLanding.tsx`, `apps/web/src/pages/tasks/useOpenableConversation.ts`

## Requirement

The web's hand-written contract of the Assistant and its client follow the new `GET /conversations`:

- The answer is read as an object with `conversations`, `total` and `nextCursor` (a string or null). Each conversation keeps today's fields and gains `firstQuestion` (text or null).
- The client can ask with `q`, `updatedFrom`, `updatedTo`, `cursor` and `limit`. A value that is not given is not sent. The client returns the three members of the answer, so a caller can read the total and ask for the next stretch.

Everything that reads the list today keeps working as before: Recent shows the five conversations that changed last, and the list the application holds for the old Assistant dock, the Tasks page and a task's origin asks the service for 200 conversations, newest first.

No page is built here.

## Acceptance

1. Asked with a search, both dates, a cursor and a limit, the client sends one `GET /conversations` whose query carries `q`, `updatedFrom`, `updatedTo`, `cursor` and `limit` with those values, and the identity headers as today. Asked with nothing, the address carries no query (test file `apps/web/src/services/assistant/listConversations.test.ts`).
2. The client returns `conversations`, `total` and `nextCursor` as the service answered them, `firstQuestion` included, null when the service sends null (same test file).
3. The list the application holds (Recent, the old dock, Tasks) is read with `limit=200` and no search, date or cursor (same test file or `apps/web/src/stores/assistant.test.ts`).
4. With six or more conversations Recent still shows exactly the five that changed last, newest first (`apps/web/src/shell/RecentConversations.test.tsx` stays green).
5. On the running application Recent shows its rows.

## Constraints

- The contract is the one fixed in the feature brief; the web changes in the same pull request as the service. No field is renamed or dropped.
- One request path through the existing fetch wrapper and identity headers; no second client.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The page, the route and See all (`02-page/02-page-and-route`).
- Client functions to rename (`03-rename`) and to delete (`04-select-and-delete`).
- Any change in `services/assistant` or to the look of Recent or the old dock.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; the test file `apps/web/src/services/assistant/listConversations.test.ts` exists.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
