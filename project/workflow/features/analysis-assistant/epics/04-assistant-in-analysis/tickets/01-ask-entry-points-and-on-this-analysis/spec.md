# Ticket 01 · Ask entry points and "On this analysis"

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Size: M · Depends on: `01-agent-knowledge/01-page-context-every-turn`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md`
- `docs/modules/02-analysis/analysis-assistant/brief.md` (Scope: Ask in the head, Ask to add; States: Empty, Unavailable)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/design/modules/02-analysis/brief.md`, "Agent interactions" (entry points: head Ask, Ask to add) and `docs/design/modules/00-shell/brief.md` ("ON THIS ANALYSIS 4 / ELSEWHERE 2", the composer "Start a new Conversation about this analysis" after pending row 42; pending row 74 "On this page / Elsewhere")
- `docs/design/05-pending.md` rows 42, 74
- `apps/web/src/pages/analyses/AnalysisHead.tsx` (the disabled Ask with "Arrives with the Assistant"), `BlockList.tsx`, `BlockDetail.tsx` (where "Ask to add" sits after a block), `apps/web/src/shell/AssistantDock.tsx`, `AllConversations.tsx`, `AssistantConversation.tsx` (starters), `src/stores/assistant.ts`, `src/services/assistant/index.ts` (`listConversations`)
- `services/assistant/src/conversation/list-conversations/` (what the list returns), `get-catalog/` (starters per page kind)
- `apps/web/src/app.config.ts` (`VITE_ASSISTANT_ENABLED`)

## Requirement

- Ask in the head is enabled when the Assistant is enabled: it opens the dock with a new Conversation whose context is the current page (the analysis and segment), and the composer focused. When the Assistant is unavailable (Shell state), Ask is absent, not disabled.
- Ask to add: a row action after the selected block in the Editor, "Ask to add", opens the dock with a new Conversation on the analysis and the composer prefilled with `Add a block after block N: ` (N the position), cursor at the end.
- Starters: a new Conversation on an analysis page shows the starters the catalog gives for its page kind (ticket `01-page-context-every-turn` made the kinds valid); the catalog rows for the six analysis kinds get starters in a migration: Editor "Explain this analysis", "Add a block that…", "Run it and tell me what changed"; Data "Explain this view"; Runs "Why did the last run fail?"; History "What changed in the last version?"; Publish "Is it ready to publish?"; Document "Summarize the Document". The composer placeholder on an analysis page reads `Start a new Conversation about this analysis`.
- All conversations: when the page has an item, the list is grouped `On this analysis N` (conversations whose first turn's `context.item.id` equals the item) then `Elsewhere N`; without an item, `On this page N` and `Elsewhere N` by page kind (row 74). The service's list endpoint returns each conversation's `page` and `item` from its first turn.
- Empty state of a Conversation on an analysis: the starters and nothing else.

## Acceptance

1. Given `/analyses/pending-by-weekday/editor` with the Assistant enabled, when the person presses Ask in the head, then the dock opens on a new Conversation with the chip `On Pending by weekday · Editor`, the composer focused, and the starters listed above for the Editor.
2. Given the Assistant disabled (`VITE_ASSISTANT_ENABLED` unset), when the Editor renders, then there is no Ask button.
3. Given a block selected in the Editor, when the person presses "Ask to add" on it, then the dock opens and the composer reads `Add a block after block 2: ` (for block 2) with the cursor at the end.
4. Given two conversations started on `pending-by-weekday` and one on Home, when All conversations opens on the Editor, then it shows `On this analysis 2` with those two and `Elsewhere 1`.
5. Given `GET /conversations`, when it is read, then each entry has `page` and `item` (null when the first turn had none).
6. Given a new Conversation on the Runs page, when it opens, then the starters include "Why did the last run fail?".

## Constraints

- Vocabulary: Conversation, All conversations, On this analysis, Elsewhere; never chat.
- The dock, tabs and history behave as `assistant-panel` and `assistant-connection` built them; only the entry points, starters and grouping change.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Ask about a selection (⌘I) and the ✦ N marker (`analysis-assistant-part-2`); the client tools (ticket 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
