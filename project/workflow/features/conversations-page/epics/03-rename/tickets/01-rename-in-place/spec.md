# Ticket 01 · Rename a conversation in place

Feature: `conversations-page` · Epic: `03-rename` · Size: M · Depends on: `01-assistant-contract/03-rename`, `02-page/02-page-and-route`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` (decisions 6, 14 and 16; "The contract", `PATCH /conversations/:id`)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 11, 12, 13, 19, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/00-shell/brief.md` ("Walkthrough and why" point 7, "Patterns fixed here", "Decision log" v3)
- `docs/design/mockups/conversation-first/project/Conversations-Hover.dc.html` (S3), `Conversations-Rename.dc.html` (S4) and the section of 2026-11-23 in `conversation-first.css` (`.cv-pen`, `.cv-rename`, `.cv-lib__plain`)
- `docs/decisions/0012-helios-ui-component-library.md`, `docs/decisions/0013-web-app-architecture.md`, `docs/decisions/0018-assistant-contract.md` with its amendment from ticket `01-assistant-contract/01-decision-record`
- `apps/web/src/services/assistant/index.ts`, `apps/web/src/services/assistant/assistant.contract.ts`
- `apps/web/src/stores/assistant.ts`, `apps/web/src/stores/assistant.types.ts`
- `apps/web/src/shell/RecentConversations.tsx`
- The page built by `02-page/02-page-and-route`
- `packages/ui/src/components/table/table.tsx`, `packages/ui/src/components/field/input.tsx`, `packages/ui/src/components/icon-button/`, `packages/ui/README.md`

## Requirement

On the page `/conversations` the name of a conversation is renamed where it is read.

- While the pointer is on a row, or the pencil of that row has keyboard focus, a pencil shows beside the name. Its accessible name and its title are "Rename". It is reached with Tab and shows on no other row.
- A double click on the name, or pressing the pencil, turns the name into a text field in the same place, with the same size and type as the name, holding the current name, with the focus in it. Its accessible name is "Name of the conversation". The first question stays under it. The field takes 120 characters at most.
- Enter, or leaving the field, saves the name through `PATCH /conversations/:id`. Esc closes the field and leaves the name as it was.
- An empty name (nothing, or only spaces) is not saved: the field stays open.
- When the name cannot be saved the field stays open with what was typed and "The name could not be saved." shows under it in the danger colour; Esc then leaves the old name.
- After a save the row and Recent show the new name without a reload. The date in Last message does not change and the row keeps its place.

The ticket includes the web client's function for the rename and the store's action that uses it. If no piece of `@helios/ui` draws the pencil and the field as the artboards do, the ticket adds that piece to `packages/ui` (with its story and test) and builds the package.

## Acceptance

1. With the pointer on a row a button "Rename" is visible beside its name; no other row shows one. With the pointer off the row it is not visible.
2. With the keyboard focus on a row's "Rename" button, that button is visible; Enter on it opens the field.
3. A double click on a name opens a text field named "Name of the conversation" in the place of the name, holding the name, focused, with the first question still under it. The field does not take more than 120 characters (`maxlength="120"`).
4. Esc closes the field; the row reads the old name and no rename is asked of the Assistant.
5. Enter with a new name closes the field; the row reads the new name; `GET /conversations` answers the new title for that id.
6. Leaving the field (a click elsewhere on the page) saves in the same way.
7. Enter or leaving with an empty name, or only spaces, leaves the field open and the stored title unchanged.
8. When the save fails the field stays open with the typed text and "The name could not be saved." is shown under it; Esc then closes the field with the old name (test in `apps/web/src/shell/ConversationsRename.test.tsx`).
9. After a save, a row of Recent that showed the old name shows the new name without a reload (same test file).
10. After a reload the page shows the saved names.

## Constraints

- The contract of the brief is not changed; identity headers as the other requests of the web client (ADR 0018).
- All text exactly as written here: "Rename", "Name of the conversation", "The name could not be saved.". Never "chat".
- Tokens only, no hex. No dialog, no menu on the row.
- The name stays plain text, not a link (decision 2).
- A change in `packages/ui` follows the ui skill and ADR 0012 and ends with `pnpm --filter @helios/ui build`.
- Nothing is logged with a name or a question.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change in `services/assistant`. Opening a conversation from its row. Selecting and deleting (epic 04). Redrawing the failed rename (pending row 247). The dark theme of these states (row 246).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; `apps/web/src/shell/ConversationsRename.test.tsx` exists and covers acceptance 4, 7, 8 and 9.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green; if `packages/ui` changed, `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green too.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
