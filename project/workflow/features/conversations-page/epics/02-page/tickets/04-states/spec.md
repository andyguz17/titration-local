# Ticket 04 · The page in its other states

Feature: `conversations-page` · Epic: `02-page` · Size: S · Depends on: `02-page/02-page-and-route`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` (Scope, decision 12)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/00-shell/brief.md` (walkthrough 9, Decision log v3)
- `docs/design/mockups/conversation-first/project/Conversations-Empty.dc.html` (S9), `Conversations-Loading.dc.html` (S10), `Conversations-Error.dc.html` (S11), `Conversations-Unavailable.dc.html` (S12); every visible text comes from them
- The page built by ticket `02-page/02-page-and-route` (the folder of the page under `apps/web/src/pages/`)
- `apps/web/src/stores/assistant.ts` (how the application decides that the Assistant cannot be reached), `apps/web/src/app.config.ts` (`assistantEnabled`)
- `apps/web/src/pages/analyses/AnalysesLanding.states.test.tsx` (a list page's states under test)
- `packages/ui/src/components/empty/empty.tsx`, `packages/ui/src/components/primitives/skeleton.tsx`, `packages/ui/src/components/table/table.tsx`

## Requirement

The page Conversations is the same page in every state: the head (title, sentence, "New conversation" disabled) and the filters line ("All", "Saved something", "Nothing saved", the search, the date control) stay; only the place of the table changes.

- No conversations. With no search and "Any time", when the Organization has no conversation: the heading "No conversations yet" and the sentence "Every conversation with the Assistant is listed here once it starts.". No button. "All" shows 0.
- Loading. While the first stretch of the list is being read: the table with its column heads, marked busy, and seven placeholder rows in place of conversations, as drawn. "All" shows no count.
- The list cannot be read. When the request for the list fails for any reason other than the Assistant not being available: the heading "Conversations could not be loaded", the sentence "Something went wrong while reading the list." and the button "Try again". "All" shows no count.
- The Assistant is not available. When the Assistant cannot be reached, by the rule the application already uses for a lost connection to it, or when it is turned off in configuration: the heading "The Assistant is not available", the sentence "Conversations are kept by the Assistant. They cannot be listed, renamed or deleted until it is back." and the button "Try again". "All" shows no count.

"Try again" reads the list again with the current search and date: the loading state shows, then the list or the state that applies.

## Acceptance

All in the test file `apps/web/src/pages/conversations/ConversationsStates.test.tsx`. The name of each test contains the words in brackets, so the validation can find it: (1) "no conversations", (2) "loading", (3) "the list cannot be read", (4) "the Assistant is not available", (5) "the head and the filters stay", (6) "Try again", one test for the error state and one for the not-available state.

1. The service answers no conversations, with no search and "Any time": "No conversations yet" and "Every conversation with the Assistant is listed here once it starts."; no "Try again" and no "Clear search and date"; "All" shows 0.
2. While the request is pending: the table has `aria-busy="true"`, shows the column heads "Conversation", "What it saved", "Last message" and seven placeholder rows; "All" shows no number.
3. The request fails (the service answers 500): "Conversations could not be loaded", "Something went wrong while reading the list." and the button "Try again"; "All" shows no number.
4. The Assistant cannot be reached: "The Assistant is not available", "Conversations are kept by the Assistant. They cannot be listed, renamed or deleted until it is back." and the button "Try again"; "All" shows no number.
5. In the four states the heading "Conversations", the sentence "Every conversation you have had with the Assistant.", the disabled "New conversation", "Saved something" and "Nothing saved" disabled, the search box and the date control reading "Any time" are present.
6. After "Try again" in the error state and in the not-available state, a new request for the list is sent; when it answers with conversations, their rows show and "All" shows the total.

## Constraints

- Every visible text exactly as in the artboards. No new copy, no spinner, no toast, no dialog.
- Parts from `@helios/ui`. If a part of `packages/ui` has to change, the package is built (`pnpm --filter @helios/ui build`): the web serves `@helios/ui` from `packages/ui/dist`.
- An empty answer under a search or a date is the no-result state of ticket `02-page/03-search-and-date`, not "No conversations yet".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A failed delete and a failed rename (`04-select-and-delete`, `03-rename`).
- The dark theme of these states (pending row 246).
- States of Recent in the menu (pending row 214).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; the test file `apps/web/src/pages/conversations/ConversationsStates.test.tsx` exists with at least one test per acceptance statement.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; when `packages/ui` changed, also `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build`.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
