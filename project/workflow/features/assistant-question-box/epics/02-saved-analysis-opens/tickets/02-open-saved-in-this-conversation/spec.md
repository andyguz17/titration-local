# Ticket 02 · Open a saved analysis in this conversation

Feature: `assistant-question-box` · Epic: `02-saved-analysis-opens` · Size: M · Depends on: `02-saved-analysis-opens/01-library-facts-for-the-assistant`

## Read first

- `docs/modules/02-analysis/assistant-opens-saved/brief.md`, sections "Always the latest", "Today's data", "Contracts and data"
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-question-box/brief.md`, points L4, L6, L7
- `AGENTS.md` (rules 1, 2, 3, 9, 13, 20, 21); `.agents/skills/ui/SKILL.md`; `.agents/skills/backend/SKILL.md`
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (client tools)
- `apps/web/src/shell/showAnalysisVersion.ts` (a client tool, and the refusal at 33-34), `apps/web/src/shell/clientTools.ts`, `apps/web/src/pages/conversation/ConversationPage.tsx` 68-121
- `apps/web/src/shell/useOpenAnalysis.ts`, `apps/web/src/shell/useStartConversation.ts` 41-50 (a Library analysis shown in a conversation that does not own it, today)
- `apps/web/src/stores/page-analysis.ts` 43-48, 136-157, 173, 190; `apps/web/src/stores/page-calculations.ts` 228-314 (refresh)
- `services/assistant/src/conversation/infrastructure/strands-event-mapper.ts` 145-217 (`line` and `link` of a client tool's result are kept on the step)
- `services/mcp/Titration/PageAnalysisTools.cs` 406-415 (`LinkTo`), `PageReportTools.cs` 433-435 (the precedent)
- `services/assistant/.agent/skills/product/analysis-versions/SKILL.md`, `pages/page-conversation/SKILL.md`

## Requirement

A client tool, `open_saved_analysis`, lets the Assistant open an analysis saved in the Library in the conversation where the person is: on its latest version, on the right, with every calculation the page shows run again on today's data. Opening makes no version and never moves the analysis out of the conversation that made it. The tool answers what was opened so the Assistant can answer from it and the turn can say it.

## Acceptance

1. Called with the id of an analysis saved in the Library of the Organization, from any conversation, the tool opens that analysis on the right on its latest version; the address carries it, so a reload shows it again.
2. The tool answers `{ opened: { analysisId, name, version, owner, mine }, dataIsCurrent, line, link }`: `version` is the latest, `mine` says whether the person of the session saved it, and `line`/`link` are kept on the turn's step.
3. The results on screen were requested again with refresh: the version line shows the current data date. The Library lists the analysis on the same version as before, and its list of versions has no new entry.
4. When the run on today's data fails, the analysis still opens with the data it had, the tool answers `dataIsCurrent: false` with the reason, and the panel tells the failure as it does for any calculation that fails.
5. Called with an id that is not a saved analysis of the Organization, the tool answers an error and opens nothing.
6. `show_analysis_version` no longer refuses an analysis this conversation shows but did not make.
7. Links the titration tools return for an analysis shown in a conversation that did not make it lead to the caller's conversation, not to the one that made it.
8. A version made here from the opened analysis shows in this conversation's list of what the turn changed, and the conversation that made the analysis still lists and opens it.

## Constraints

- `analyses.conversation_id` is never changed; no move endpoint for analyses.
- The tool takes an analysis id only: no version argument (the latest is always the one in use).
- The tool is declared with the other client tools of the conversation page and described in the Assistant's skills where `show_analysis_version` is; tests that list the client tools follow.
- Vocabulary of AGENTS.md rule 9; no dialog, no notice other than the existing failure notice.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The line "Opened ..." in the turn's list and the line under the composer: ticket 03.
- When the Assistant uses the tool: ticket 04.
- A loader of its own while it opens: the panel's existing loading state.
- Permissions per person (pending row 234).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check`, `pnpm --filter @titration/web test`, `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test` and `pnpm --filter @titration/mcp test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
