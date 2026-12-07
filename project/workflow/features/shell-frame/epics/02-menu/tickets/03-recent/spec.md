# Ticket 03 · Recent in the menu

Feature: `shell-frame` · Epic: `02-menu` · Size: S · Depends on: `01-ui-frame-parts/03-sidebar-recent`, `02-menu/02-app-menu`

## Read first

- `docs/modules/00-shell/shell-frame/brief.md` ("Behaviour", "States", "Contracts and data")
- `/home/andres/Helios/titration/.claude/workflow/features/shell-frame/brief.md` ("Decisions from the briefing" 2 and 4)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Composition")
- `docs/decisions/0018-assistant-contract.md` (`GET /conversations`: Organization scoped, newest change first, the title rule)
- `docs/design/mockups/conversation-first/project/Main.dc.html` (Recent)
- `apps/web/src/shell/AppSidebar.tsx`, `apps/web/src/stores/assistant.ts` (`conversations`, `loadConversations`), `apps/web/src/services/assistant/index.ts`, `apps/web/src/app.config.ts` (`assistantEnabled`)

## Requirement

Between Tasks and the foot, the menu shows Recent: the label "Recent" with "See all" beside it, and the five conversations of the Organization that changed last, newest first, each by its title on one line.

Nothing here can be opened yet: the rows and "See all" are painted disabled (the Conversation page and the Conversations page enable them).

The list is read when the frame loads and again when the Organization changes, and it follows the list the application already holds, so a conversation started or continued in the Assistant panel shows up in Recent without a reload.

With nothing to list (no conversations, the list still loading, the list could not be read, the Assistant unreachable or turned off in configuration) the menu shows the label "Recent" and the disabled "See all" with no rows and no other text. No new copy, no spinner, no error line.

## Acceptance

1. With six or more conversations, Recent shows exactly five rows, ordered newest change first; each row shows the conversation's title.
2. A title longer than the menu's width is cut on one line.
3. Every row and "See all" are disabled; pressing them changes neither the address nor the page and does not open the Assistant panel.
4. After a question is sent in the Assistant panel in a new conversation, that conversation's title is the first row of Recent without reloading.
5. With no conversations, while loading, and when the list cannot be read: the label and "See all", zero rows, no other text (unit tests cover the three cases).
6. No row is marked current.

## Constraints

- Use the Recent parts from `@helios/ui` (ticket `01-ui-frame-parts/03-sidebar-recent`); no hand-rolled markup.
- Reuse the existing reading of conversations; no second request path, no change to the Assistant.
- Requests carry the Organization as today (ADR 0018); nothing is filtered by person (pending row 234).
- Vocabulary: "Recent", "See all"; never "chat".
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Opening or marking a conversation (`conversation-page`). The page See all opens (`conversations-page`). Drawn empty, loading or error states (pending row 214).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
