# Ticket 01 · Assistant store

Feature: `assistant-panel` · Epic: `01-dock-and-list` · Size: M · Depends on: none

## Read first

- `docs/modules/00-shell/assistant-panel/brief.md` (sections "Contracts and data", "Behaviour")
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-panel/brief.md` (decisions 3, 5 and the "Given by the repo" row)
- `AGENTS.md` (rules 1, 2, 9, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0013-web-app-architecture.md`
- `apps/web/src/stores/shell.ts` and `apps/web/src/stores/theme.ts` (zustand `persist` already in use), `apps/web/src/stores/session.ts` (Organization name)
- `apps/web/src/shell/boundary.test.ts`

## Requirement

A zustand store `apps/web/src/stores/assistant.ts` owns everything the Assistant panel shows, and fixes the turn shape that `assistant-connection` will reuse.

Shapes (TypeScript types exported from the store module or a sibling `assistant.types.ts`):

- Turn: `id`, `question` (text), `context` (`{ page: { path, label }, item?: { id, kind } }`), `answer` (rich text source string, empty until answered), `sources` (`{ run?: string, dataMode?: string, dataAsOf?: string }` or `null`), `status` (`"pending" | "answered" | "unavailable" | "stopped"`), `createdAt` (ISO string).
- Conversation: `id`, `title`, `origin` (`{ path, label }`, the page where it was started), `turns`, `createdAt`, `updatedAt`.

State: conversations, open tab ids in order, active conversation id (`null` shows the list), dock `open` (boolean), dock `width` (`"normal" | "wide"`).

Actions, named this way:

- `openDock`, `closeDock`, `toggleDock`, `setWidth`.
- `newConversation(origin)`: creates a conversation titled "New conversation", opens it as the last tab, makes it active and opens the dock.
- `openConversation(id)`: adds a tab if missing, makes it active.
- `closeTab(id)`: removes the tab only; the next tab to the left, else to the right, else `null` becomes active.
- `showAll()`: active becomes `null`.
- `addQuestion(conversationId, text, context)`: appends a turn with status `pending`, returns the turn id, sets the title from the question if the title is still "New conversation", updates `updatedAt`.
- `settleTurn(conversationId, turnId, patch)`: sets status, answer and sources.

Title rule: the question's first words, whitespace collapsed, cut at 40 characters on a word boundary when possible, with "…" appended when cut.

Persistence: zustand `persist` to localStorage under the key `titration.assistant.<organization name>`, the name read from `useSessionStore().organization.name`. Everything above is persisted. At most 50 conversations: when one is added beyond 50, the conversation with the oldest `updatedAt` that is not open as a tab is dropped.

## Acceptance

1. Store tests cover: a new conversation opens a tab, is active and opens the dock; closing a tab keeps the conversation and moves the active tab as described; `showAll` sets active to `null`; the title rule (a short question kept whole, a long one cut at 40 characters with "…"); the 51st conversation drops the oldest closed one and never an open tab; persisted state round-trips through localStorage under `titration.assistant.<organization name>`.
2. `pnpm --filter @titration/web test` passes with these tests included, and `pnpm --filter @titration/web check` is green.
3. `apps/web/src/shell/boundary.test.ts` still passes: the store imports no React component and no page.

## Constraints

- Vocabulary: Conversation, never chat (AGENTS.md rule 9), in names, types, storage keys and comments.
- No logging; question text may contain protected health information (rule 12).
- No new dependency.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any UI; the service call (`02-ask-and-unavailable/01-send-turn-service`); server-side history; deleting conversations.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
