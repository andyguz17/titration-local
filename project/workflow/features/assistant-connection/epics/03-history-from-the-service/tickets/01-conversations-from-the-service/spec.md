# Ticket 01 · Conversations from the service

Feature: `assistant-connection` · Epic: `03-history-from-the-service` · Size: M · Depends on: `02-web-connection/06-unavailable`

## Read first

- `docs/modules/00-shell/assistant-connection/brief.md` (Behaviour: "All conversations lists what the service stored")
- `docs/design/05-pending.md` rows 70, 73, 74 (empty list copy, footnote, section names)
- `docs/decisions/0015-assistant-contract.md` (`GET /conversations`, `GET /conversations/{id}`)
- `AGENTS.md` (rules 9, 10, 12)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/shell/AllConversations.tsx`, `AssistantTabs.tsx`, `apps/web/src/stores/assistant.ts` (`loadConversations`, `openConversation`)
- `packages/ui/src/components/assistant-panel/` (`ConversationList*`)

## Requirement

The list and the open conversation are the service's.

- On dock open and on every switch to the All conversations view the store calls `loadConversations()`; the list renders the result: sections "On this page" (origin path equals the current page path) and "Elsewhere", rows with title, when (`open · HH:mm` for open tabs, else the relative time as `assistant-panel` formats it) and meta `<origin label> · N turns` (`1 turn`), newest `updatedAt` first inside each section; the search box filters by title as before. Local conversations with no turn yet (not `remote`) are listed too, at the top of "On this page", so a conversation just started is not lost.
- Opening a row calls `openConversation(id)`, which fetches the turns when they are not loaded; while loading, the conversation view shows the library's busy status; the turns then render exactly as live ones (thought folded, status lines, sources).
- The footnote reads `Conversations are kept by the Assistant for each Organization.` (row 73, second phase). The empty state keeps row 70's copy.
- While `connection` is unavailable and the list cannot be loaded, the list shows the last loaded result if any, else the empty state, plus the panel explanation of ticket 06.
- Tab close keeps the conversation on the service (nothing is deleted).

## Acceptance

1. Store tests: `loadConversations` replaces remote conversations with the server list and keeps local ones; `openConversation` fetches turns once and not again when loaded.
2. List tests with a mocked store: two remote conversations with origin `/` on page `/` render under "On this page" with `1 turn` and `2 turns`; one with origin `/sources` renders under "Elsewhere" with its label; the footnote text is exact; a failed load with no cached list renders the empty state.
3. `grep -rniE "\bchats?\b" apps/web/src` finds nothing outside tests that assert absence.
4. `pnpm --filter @titration/web check` and `test` green.

## Constraints

- Vocabulary (rule 9): Conversation, Assistant, Organization; "turns" in the meta.
- No persistence of conversations in the browser (ticket 02 of epic 02).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Deleting or renaming; search beyond title; pagination beyond the service's 200.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
