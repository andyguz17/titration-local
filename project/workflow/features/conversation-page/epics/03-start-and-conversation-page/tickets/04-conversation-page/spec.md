# Ticket 04 · The conversation page

Feature: `conversation-page` · Epic: `03-start-and-conversation-page` · Size: L · Depends on: `01-ui-parts/05-thread-status-line`, `03-start-and-conversation-page/02-one-conversation-per-page-store`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Behaviour", "States", "Components from `@helios/ui`", scenarios S2, S3, S5)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Understanding", "Decisions from the briefing" 2 and 4, "Settled by logic") and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/03-start-and-conversation-page/epic.md` (scenarios S2, S3, S5, S6; "Notes for the tickets", `04-conversation-page`)
- `AGENTS.md` (rules 1, 2, 9, 10, 13, 18, 20)
- `.agents/skills/ui/SKILL.md` ("Rules fixed by the design", "Component library", "Composition", "Checks")
- `docs/design/modules/01-conversation/brief.md` ("Patterns fixed here", "States"); artboards `docs/design/mockups/conversation-first/project/Quick-Fact.dc.html`, `Cannot-Answer.dc.html` (the thread column, the composer at the foot, "Worked for N s", the line under the answer) and `Artifact-Making.dc.html` (its left column only: what is done so far, the live line, Stop, "Add something while it works"); `docs/design/05-pending.md` rows 239, 240 and 244
- `docs/decisions/0013-web-app-architecture.md`, `docs/decisions/0018-assistant-contract.md`, `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `apps/web/README.md` ("Layers", "Assistant dock" for how a turn is drawn today, "Describe it and the Plan", "Client tools", "Rules"); `packages/ui/README.md` ("Assistant parts")
- `apps/web/src/shell/AssistantConversation.tsx`, `AssistantComposer.tsx`, `AssistantTrace.tsx`, `trace.ts`, `AssistantAnswerView.tsx`, `AssistantConfirmation.tsx`, `AssistantPlanSteps.tsx`, `AssistantQuestionView.tsx`, `AssistantTurnStatus.tsx`, `AssistantTurnDocuments.tsx`, `AssistantSlashMenu.tsx`, `slashCommands.ts`, `AssistantNotConnected.tsx`, `useFollowEnd.ts`, `currentPage.ts`, `Shell.tsx` and their tests (`AssistantTrace.test.tsx`, `trace.test.tsx`, `AssistantFollow.test.tsx`, `AssistantComposer.test.tsx`, `AssistantConversation.isolation.test.tsx`)
- `packages/ui/src/components/split/split.tsx` (`SplitConversation`, `SplitConversationBody`, `SplitConversationFoot`), `packages/ui/src/components/assistant-panel/trace.tsx` (`Trace`, `formatWorked`), `turn-status.tsx`, `packages/ui/src/components/composer/composer.tsx`; the status line of `01-ui-parts/05-thread-status-line`
- `apps/web/src/stores/assistant.ts` (with what ticket 02 added), `apps/web/src/pages/analyses/AnalysisScaffold.tsx` (how a page shows that its item does not exist)

## Requirement

`/conversations/:id` shows one conversation, in `apps/web/src/pages/conversation/`: the thread in a centred column that scrolls on its own, and the composer docked at the foot of that column (`SplitConversation`, `SplitConversationBody`, `SplitConversationFoot`; no artifact on the right). The thread is moved out of the dock by reusing the existing views; nothing of them is redrawn.

Each turn reads, in order, as today: the question; its documents; the line of work; the questions the Assistant asked; the Plan card; the answer; the line under the answer; the status.

- While the Assistant works: what is done so far (the steps finished in this turn), one live line of what it is doing, and Stop in the composer in place of Send.
- When it ends: the work folds into the line "Worked for N s", where N is the time from the turn's start to its end, written with `formatWorked`. The line reads "Worked for N s" and nothing else: no count of steps, and the same words for a turn with no tool steps (which the dock labelled "Thought for N s"). Pressing it opens the existing trace of steps under the line, and pressing it again closes it.
- The answer (`AssistantAnswerView`), and under it the existing sources line. The line ends with "How this was counted", which opens the same trace as "Worked for N s".
- Stop stops the work: the turn shows the existing stopped status and the composer accepts a new message. A failed turn and a turn that could not be sent show the existing status with Retry, which asks again.
- The Plan, as today: the card with its name, its steps and "Approve plan"; nothing is created until it is approved; after approval the steps show their progress; a Plan that stopped shows "Stopped after step N of M" with Continue.
- A question from the Assistant with its options, and a confirmation, as today; text typed while the Assistant waits for an answer is that answer.
- The thread follows the newest text while it is at the end of the column; scrolling up pauses the follow, and sending a message or opening a conversation goes to the end (`useFollowEnd`, on the column's own scroll region; the window never scrolls).

The composer of the conversation:

- Named "Message to the Assistant". Placeholder "Ask a follow-up"; "Add something while it works" while the Assistant works; the existing "Waiting for your answer" while the Assistant waits for an answer to its question or a confirmation.
- No "On <page>" chip and no selection chip.
- Attach is drawn disabled, as on the artboards.
- Typing `/` lists the commands of the conversation (`GET /catalog?page=conversation`) with the existing slash menu; a message that starts with a command sends that command.
- Sending asks in the conversation of the address, with the conversation page as context (`kind` `conversation`).

States, all with existing lines (pending row 244):

- A conversation being opened: the existing loading line, "Loading the conversation".
- An address whose id the Assistant does not know: the page says the conversation does not exist, "This conversation does not exist.", in the way a page says today that an analysis or a report does not exist; no thread and no composer.
- The Assistant not reachable: "The Assistant is not connected yet. Your question is kept in this conversation." (the existing not-connected notice with these words; it no longer mentions a search shortcut). The question stays in the thread with "Not sent · the Assistant is not connected · Retry".
- Stopped and failed: the existing status, as above.

`apps/web/README.md` describes the conversation page where it describes the dock's conversation today (the section stays until epic 05 rewrites it; add the page, do not describe a removed dock).

## Acceptance

1. `/conversations/<id>` of an existing conversation shows its thread in a column centred in the page with the composer at the foot of the column; the thread scrolls inside the column and the window does not scroll.
2. After a question is sent: the question shows in the thread; while the Assistant works there is one live line and the composer shows Stop in place of Send, with the placeholder "Add something while it works".
3. When the answer ends: a line starting with "Worked for" and a number of seconds, the answer under it, and under the answer a line that ends with "How this was counted"; the composer shows Send and the placeholder "Ask a follow-up".
4. Pressing "Worked for N s" opens the trace of steps under it, and pressing it again closes it; pressing "How this was counted" opens the same trace.
5. Pressing Stop while the Assistant works ends the work: the turn shows "Stopped", the composer shows Send again and a new message can be sent and is answered.
6. Asking for something the Assistant plans shows a card with steps, "Reject" and "Approve plan"; after "Approve plan" the button is gone and the card shows the progress of its steps ("Plan approved <time> · k of n done").
7. A question from the Assistant shows its options as buttons; pressing one answers it and the turn goes on.
8. Typing `/` in the composer opens the list of commands; it lists `/attention` and `/fresh`.
9. The composer has no "On" chip; Attach is disabled.
10. An address with an id the Assistant does not know shows "This conversation does not exist." and neither a thread nor a composer.
11. With the Assistant not reachable, a sent question stays in the thread with "Not sent · the Assistant is not connected · Retry", and the page shows "The Assistant is not connected yet. Your question is kept in this conversation."
12. While a conversation is being opened the page shows "Loading the conversation" (unit test).
13. `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` exit 0.

## Constraints

- Rule 9: never "chat"; it is the Assistant, a Conversation, a Plan.
- Rule 10: functionality that exists today and is not drawn in the conversation-first artboards (the Plan card, Approve plan, questions, confirmations, the slash menu, the trace, the stopped and failed status) is kept with its existing components, unchanged in look; it is not redesigned and not dropped (pending rows 239, 240, 244).
- Reuse the existing views: `AssistantTrace`, `AssistantConfirmation`, `AssistantPlanSteps`, `AssistantQuestionView`, `AssistantTurnStatus`, `AssistantAnswerView`, `AssistantTurnDocuments`, `AssistantSlashMenu`, `AssistantNotConnected`, `useFollowEnd`. They may be adapted to serve the page; the dock keeps working with them until epic 05 removes it.
- `formatWorked` and the other `@helios/ui` parts are used as they are; a change to a library part is stated in the report.
- Compose `@helios/ui` parts only; colours only from the theme.
- Layer rules of `apps/web/README.md`: the page reads stores and never calls the HTTP client; only `shell/` imports `react-router`; `src/shell/boundary.test.ts` stays green.
- Rule 2: list in the report the callers and tests of every existing view touched. Rule 20: tests of behaviour this ticket changes are changed here; a test is added only for a rule (the placeholder by state, the not-found state, the follow of the end in the column), not for markup.
- No change to the Assistant service.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- Held Plan (manual validation 2026-11-23, owner rule "we do not lie"): a Plan that would make an analysis or report shows Approve plan disabled with its hint, and nothing is created or opened by any path. A typed message while a held Plan waits must not approve it: the web first stops the waiting turn (ADR 0018, "Stop on a waiting turn closes it as stopped") and then sends the message as a new question. The held card then reads Stopped. No change to the Assistant service or its contract; no copy of the service's word list in the web.

## Out of scope

- Suggestions under the last answer (`04-the-whole-answer/01-suggestions-under-the-answer`).
- Links of an answer opening inside the product and the words "From your data · as of …" of the sources line (`04-the-whole-answer/02-links-and-data-date-line`).
- A message sent while the Assistant works waiting in the thread, "Send now" and remove (`04-the-whole-answer/03-queue-and-send-now`); until then Enter is held while the Assistant works, as today.
- The title in the top bar and Recent (ticket `05-recent-and-title`).
- The artifact, its row in the conversation and the split with the artifact on the right (`analysis-artifact`); enabling Attach (`conversation-documents`).
- Removing the dock and the dock-only parts of `AssistantConversation.tsx` and `AssistantComposer.tsx` (`05-retire-dock-ask-palette-home/01-remove-dock-and-palette`).
- How the Assistant words an answer.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets (nothing new is logged by this ticket).
- Nothing committed; the report lists the files touched.
