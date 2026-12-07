# Ticket 02 · Remove the Assistant controls of the earlier pages

Feature: `conversation-page` · Epic: `05-retire-dock-ask-palette-home` · Size: M · Depends on: `05-retire-dock-ask-palette-home/01-remove-dock-and-palette`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Scope", "Planning notes")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Decisions from the briefing" 1; "Scope": Out, the earlier-design pages)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/05-retire-dock-ask-palette-home/epic.md` (scenario S2, "Notes for the tickets")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/05-retire-dock-ask-palette-home/tickets/01-remove-dock-and-palette/spec.md` (the table of names that ticket leaves for this one)
- `AGENTS.md` (rules 2, 9, 13, 18, 20)
- `.agents/skills/ui/SKILL.md` ("Checks") and `.agents/skills/backend/SKILL.md` (the procedure of rule 2)
- `apps/web/README.md` ("Describe it and the Plan", "Client tools") and `docs/design/05-pending.md` row 245
- In `apps/web/src/pages/analyses/`: `AnalysisHead.tsx`, `BlockDetail.tsx`, `DescribeDetail.tsx`, `NewAnalysis.tsx`, `NewAnalysisList.tsx`, `new-analysis.ts`, `SelectableChart.tsx`, `BlockOutputView.tsx`, `AnalysisDocument.tsx`, `BlockList.tsx`, `askedBlock.ts`, `AnalysisScaffold.tsx`, `useAnalysisClientTools.ts`, `analysis-tools.ts`, `analysis-run-tools.ts`
- In `apps/web/src/pages/reports/`: `ReportHead.tsx`, `ReportsLanding.tsx`, `DraftWithAssistant.tsx`, `SectionDetail.tsx`, `SectionList.tsx`, `PlacedFromTheRun.tsx`, `ReportDocument.tsx`, `report-selection.ts`, `writingSection.ts`, `ReportScaffold.tsx`, `useReportClientTools.ts`, `report-tools.ts`
- In `apps/web/src/pages/tasks/`: `TasksLanding.tsx`, `TaskDetail.tsx`, `useOpenableConversation.ts`
- `apps/web/src/shell/usePageClientTools.ts`, `clientTools.ts`, `askAboutSelection.ts`, `useTextSelection.ts`, `ConversationsMarker.tsx`, `useConversationCounts.ts`
- `apps/web/src/stores/assistant.ts`, `assistant.handover.ts`, `assistant.question.ts`, `assistant.plan.ts`

## Requirement

Analyses, Reports and Tasks lose every control that opened or pointed at the Assistant, the Describe flow and the tools those pages offered the Assistant. Nothing is redirected to the conversation page. The pages keep opening by address inside the frame, and what a person does by hand on them (New analysis, add and edit a block, run, save a version, write a section, create and finish a task) keeps working.

Removed (every path verified in the worktree; relative to `apps/web/src/`):

| Page | What leaves | Where |
|---|---|---|
| Analyses | The head's Ask | `pages/analyses/AnalysisHead.tsx` |
| Analyses | "Ask to add" and "Fix this problem"; the selection of text in a block | `pages/analyses/BlockDetail.tsx` |
| Analyses | The Describe flow: "Describe it to the Assistant" on New analysis and the `start=describe` parameter. "Start from the data" and the templates stay | `pages/analyses/DescribeDetail.tsx` (deleted; only `NewAnalysis.tsx` imports it), the `describe` start in `NewAnalysis.tsx` and `NewAnalysisList.tsx`, the `DESCRIBE_*` texts in `new-analysis.ts` |
| Analyses | Ask on a chart point | `pages/analyses/SelectableChart.tsx` (deleted; only `BlockOutputView.tsx` imports it, which then draws the chart without selection) |
| Analyses | The conversation markers and the selection of text in the Document | `pages/analyses/AnalysisDocument.tsx`, `BlockList.tsx` |
| Analyses | "The Assistant is asking about this block" and "Question in the Conversation" | `pages/analyses/askedBlock.ts` (deleted; used by `BlockDetail.tsx` and `BlockList.tsx`), `askedBlockOf` in `stores/assistant.question.ts` |
| Analyses | The page's client tools | `pages/analyses/useAnalysisClientTools.ts` (mounted by `AnalysisScaffold.tsx`), `analysis-tools.ts`, `analysis-run-tools.ts` |
| Analyses | The hand-over of a Plan from New analysis to the Editor | `stores/assistant.handover.ts`, `assistant.handover.test.ts` and its use in `stores/assistant.ts` (`handOverPath`, `whenEditorReady`, `withMovedPlan`, `withStayedPlan`) |
| Reports | The head's Ask, on a report and on the landing | `pages/reports/ReportHead.tsx`, `ReportsLanding.tsx` |
| Reports | "Draft with assistant" | `pages/reports/DraftWithAssistant.tsx` (deleted; only `SectionDetail.tsx` imports it) |
| Reports | "Ask about it" on a placed number, pressing a placed table or figure to ask about it, the selection of text | `pages/reports/PlacedFromTheRun.tsx`, `report-selection.ts` (deleted; used by `PlacedFromTheRun.tsx` and `ReportDocument.tsx`), `ReportDocument.tsx`, `SectionDetail.tsx`. The strip of a selected number keeps what it is, where it comes from and "Open the analysis" |
| Reports | "The Assistant is writing this section" and the "Writing" row text | `pages/reports/writingSection.ts` (deleted; used by `SectionDetail.tsx` and `SectionList.tsx`), `writingSectionOf` in `stores/assistant.plan.ts`, `stores/assistant.writing.test.ts` |
| Reports | The conversation markers; the disabled "Ask to add" of the section list (not named in the notes; scenario S2 says no page shows "Ask to add") | `pages/reports/ReportDocument.tsx`, `SectionList.tsx` |
| Reports | The page's client tools | `pages/reports/useReportClientTools.ts` (mounted by `ReportScaffold.tsx`), `report-tools.ts` |
| Tasks | The head's Ask and "Ask to add" | `pages/tasks/TasksLanding.tsx` |
| Tasks | "Open the Conversation" and "Do it with the assistant" | `pages/tasks/TaskDetail.tsx`, `pages/tasks/useOpenableConversation.ts` (deleted; only `TaskDetail.tsx` imports it) |
| Shell | The hook pages used to register tools | `shell/usePageClientTools.ts` (deleted; only the two page hooks above import it). `shell/clientTools.ts`, `shellClientTools.ts` and `useShellClientTools.ts` stay: `navigate` and `describe_page` use them |

Left by ticket 01 and deleted here once their last caller is gone (grep each first): `shell/askAboutSelection.ts`, `shell/useTextSelection.ts`, `shell/ConversationsMarker.tsx`, `shell/useConversationCounts.ts` with `conversationsAboutBlock` in `stores/assistant.question.ts` when nothing else reads it, and the store actions `openDock`, `draftHere`, `askHere` and `showConversationsAbout`. `startAsking`, `askAbout`, the selection store (`stores/selection.ts`, `selection.types.ts`) and the `selection` of the turn context still have a caller in `pages/home/` (`HomeAskButton.tsx`, `NeedsYou.tsx`, `attention-row-selection.ts`): they stay for `03-remove-home` unless grep shows that caller is already gone.

Tests that go or are rewritten in the same change (verified to exist): in `pages/analyses/` `AnalysisAsk.test.tsx`, `AnalysisChartSelection.test.tsx`, `AnalysisTextSelection.test.tsx`, `AnalysisConversationMarker.test.tsx`, `AnalysisClientTools.test.tsx`, `AnalysisQuestion.test.tsx`, `NewAnalysisDescribe.test.tsx`, and the parts of `NewAnalysis.test.tsx`, `BlockCode.problems.test.tsx` and `AnalysisDataSegment.test.tsx` that name a removed control; in `pages/reports/` `DraftWithAssistant.test.tsx`, `ReportClientTools.test.tsx`, `ReportConversationMarker.test.tsx`, `ReportSelection.test.tsx`, `SectionWriting.test.tsx` and the part of `ReportFrame.test.tsx` that names a removed control; in `shell/` the parts of `TaskDetail.test.tsx`, `TaskFromAssistant.test.tsx`, `TasksNavigation.test.tsx` and `TasksStates.test.tsx` that name a removed control; in `stores/` `assistant.draft.test.ts` and the cases of `assistant.test.ts`, `assistant.pause.test.ts` and `assistant.plan.test.ts` about a removed action.

What stays and is easy to remove by mistake: the line "through the Assistant" in a task's Activity and the origin texts of `pages/tasks/rows.ts` ("From the Ask bar" is a record of how a stored task was created, sent by the service); `AgentSparkIcon` where it marks a record, not a control; "New analysis", "New report", "New task".

## Acceptance

1. `/analyses`, `/analyses/new`, an analysis opened from the list (Editor and Document), `/reports`, `/reports/new`, an open report, `/tasks` and a task's detail each open inside the frame (the menu and the top bar around them).
2. None of those pages shows a control named "Ask", nor the texts "Ask to add", "Fix this problem", "Describe it to the Assistant", "Draft with assistant", "Ask about it", "Do it with the assistant" or "Open the Conversation", in any letter case.
3. None shows a `✦` marker beside a block or a section.
4. `/analyses/new` lists "Start from the data" and no "Describe it to the Assistant"; `/analyses/new?start=describe` opens the same page as `/analyses/new`.
5. Selecting text in a block, a Document or a section shows no Ask toolbar; a chart of a block draws without an Ask on its points.
6. What a person does by hand still works: an analysis is created, a block is added to it, and a task is marked done from its page.

## Constraints

- AGENTS.md rules 2, 9, 13 and 20: grep every name before deleting it; delete the tests of what is removed in this change; no compatibility path (no redirect of `start=describe`, no hidden control), no flag, no commented-out code; comments that describe a removed control are corrected or deleted. The report lists every file deleted and every name left for ticket 03.
- No control is redirected to the conversation page and none is drawn disabled: the owner decided they leave (briefing decision 1).
- The page guides and commands of these pages in `services/assistant` are not touched (they have no caller and leave with the pages, pending row 245). No change in `services/`.
- `VITE_ASSISTANT_ENABLED` is no longer read by these pages once their controls are gone; it keeps gating the conversation pages and Recent.
- The pages keep opening by address; their routes in `apps/web/src/shell/router.tsx` do not change.
- `ChartFromSpec` of `@helios/ui` is not changed here; the web only stops passing it an Ask.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Home page and its Ask buttons: `05-retire-dock-ask-palette-home/03-remove-home`.
- The parts of `@helios/ui` these controls used (`ConversationMarker`, `SelectionToolbar` and the rest): `05-retire-dock-ask-palette-home/04-remove-dock-parts-from-ui`.
- `apps/web/README.md` ("Describe it and the Plan", "Client tools"): `05-retire-dock-ask-palette-home/05-roadmap-and-design-system`.
- Any other change to Analyses, Reports or Tasks, and deleting those pages (pending row 245, after the Analysis module). The artifact that replaces them: `analysis-artifact`.

## Definition of done

- The tests of what stays pass; the tests of what was removed are gone.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched, the files deleted and the names left for ticket 03.
