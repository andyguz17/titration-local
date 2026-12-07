# Ticket 03 · A task whose conversation was deleted

Feature: `conversations-page` · Epic: `04-select-and-delete` · Size: S · Depends on: `01-assistant-contract/04-delete`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/conversations-page/brief.md` (decision 4; "The contract")
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 11, 13, 19, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/07-tasks/brief.md` ("Artboards" T4, "Decision log" v2)
- `docs/design/mockups/conversation-first/project/Task-Origin-Deleted.dc.html` (T4) and `.cv-line--gone` in the section of 2026-11-23 of `conversation-first.css`
- `docs/decisions/0018-assistant-contract.md` (`GET /conversations/:id`, 404 `conversation_not_found`)
- `apps/web/src/pages/tasks/TaskDetail.tsx` (the From line), `apps/web/src/pages/tasks/useOpenableConversation.ts`, `apps/web/src/pages/tasks/rows.ts`
- `apps/web/src/services/assistant/index.ts`, `apps/web/src/stores/assistant.ts`, `apps/web/src/app.config.ts` (`assistantEnabled`)
- `apps/web/src/shell/TaskDetail.test.tsx`, `apps/web/src/shell/TaskFromAssistant.test.tsx`

## Requirement

On the Tasks page, the origin of a task made by the Assistant tells the truth about its conversation.

- The conversation exists: the origin text and the action "Open the Conversation", as today.
- The conversation no longer exists: the origin text stays, there is no "Open the Conversation", and after the origin text comes "Conversation · deleted, it can no longer be opened" in the muted colour of the artboard.
- The Assistant is turned off in configuration or is not available, or the question could not be answered: the origin text alone, as today. Nothing about deletion is claimed.

Whether the conversation exists is learned by asking the Assistant for that conversation (`GET /conversations/:id`; 404 `conversation_not_found` means it no longer exists), never by looking for it in the list the application holds, because that list now comes in stretches. Until the Assistant has answered, the origin text shows alone.

Tasks made by hand or from the Ask bar are not touched.

## Acceptance

1. A task made by the Assistant whose conversation exists shows "From the Assistant" and "Open the Conversation", and not the text "deleted, it can no longer be opened".
2. After that conversation is deleted and the task is opened again, its From shows "From the Assistant" followed by "Conversation · deleted, it can no longer be opened" and no "Open the Conversation".
3. A task whose conversation is not among the newest 50 of the Organization but exists still shows "Open the Conversation" (test in `apps/web/src/shell/TaskDetail.test.tsx`).
4. With the Assistant turned off, and with the Assistant not available, the From shows "From the Assistant" alone: no action and no text about deletion (same test file).
5. A task made by hand shows "Created by hand" with neither the action nor the text about deletion.

## Constraints

- The text exactly: "Conversation · deleted, it can no longer be opened". Never "chat".
- Only a 404 `conversation_not_found` counts as deleted; any other failure claims nothing.
- "Open the Conversation" keeps doing what it does today.
- Tokens only, no hex.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change in `services/assistant` or `services/titration`. Storing the name of the conversation on the task. The page Conversations. Redrawing the Tasks detail as artboard T4 lays it out ("Where it comes from").

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass; `apps/web/src/shell/TaskDetail.test.tsx` covers acceptance 1 to 5.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
