# Ticket 02 · Composer and context chip

Feature: `assistant-panel` · Epic: `02-ask-and-unavailable` · Size: M · Depends on: `02-ask-and-unavailable/01-send-turn-service`, `01-dock-and-list/02-dock-in-shell`

## Read first

- `docs/modules/00-shell/assistant-panel/brief.md` (sections "Behaviour", "States")
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-panel/brief.md` (decisions 3 and 5)
- `docs/design/modules/00-shell/brief.md` ("Walkthrough and why" point 5, "States": Assistant unavailable)
- `docs/design/mockups/shell/Assistant-Tabs.dc.html` (turn and composer)
- `docs/design/05-pending.md` rows 42, 65, 66
- `AGENTS.md` (rules 1, 9, 10, 12, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0013-web-app-architecture.md`
- `packages/ui/src/components/composer/composer.tsx`, `packages/ui/src/components/context-chip/context-chip.tsx`, `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (`AssistantTurn`, `AssistantQuestion`), `packages/ui/src/components/assistant-panel/assistant-panel.tsx` (`AssistantUnavailable`, `AssistantBody`)
- `apps/web/src/stores/assistant.ts`, `apps/web/src/services/assistant/`, `apps/web/src/shell/entries.ts`

## Requirement

The panel shows the active conversation as a document and a composer at the bottom; the list view (no active conversation) also shows the composer under the list.

- Composer: the library's `Composer` with the placeholder "Ask about this page" and the accessible name "Message to the Assistant"; no "/" or "@" tools (out of scope); Send disabled while the text is empty or whitespace. Enter sends, Shift+Enter adds a line, as the library's composer does.
- Context chip: a `ContextChip` in the composer naming the current page by its menu label (for example "Home"), updated when the person navigates. Not removable in this feature.
- Store action `ask(text)`, with the context `{ page: { path, label } }` of the current page: if a conversation is active, appends the question there; otherwise creates a new conversation with that page as its origin. It then calls `sendTurn` and settles the turn with the result (status `unavailable`). Pages and shell components call the store, never the service.
- Each turn renders the question with `AssistantQuestion`; a turn with status `unavailable` shows `AssistantUnavailable` under it with the text "The Assistant is not connected yet. Your question is kept in this conversation."
- After sending, the composer is empty and keeps focus; the document scrolls to the new turn.
- The conversation title follows the store's title rule (first question, 40 characters, "…").

## Acceptance

1. In an active conversation on Home, sending "How many runs failed this week?" shows the question as a turn, the unavailable sentence under it, an empty and focused composer, and the chip "Home".
2. Navigating to another page changes the chip to that page's menu label.
3. Send is disabled with an empty composer; Shift+Enter does not send.
4. Sending from the list view creates a conversation, makes it active and shows the question with the unavailable sentence.
5. A question of more than 40 characters titles the conversation with its first words and "…".
6. Tests cover `ask` (active and new conversation, settled as unavailable) and the rendered turn.

## Constraints

- Library parts only; no hand-rolled `textarea` or `button`. A gap is fixed in `packages/ui` with its fidelity check.
- Copy exactly as above (pending rows 65 and 66). Vocabulary (rule 9).
- No logging of question text (rule 12).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Tabs and New conversation (ticket 02-03), the palette hand-off (ticket 02-04), rendering answers (epic 03), Connecting, Stop, slash menu.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
