# Ticket 02 · Open an analysis from the Library

Feature: `library-page` · Epic: `04-open-from-library` · Size: M · Depends on: `03-library-page/02-page-and-table`, `04-open-from-library/01-version-suggestions`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 20)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/library-page/brief.md` (decisions 2, 3, 11, 12 and the copy list)
- `docs/design/mockups/conversation-first/project/Artifact-FromLibrary.dc.html`, `docs/design/modules/11-library/brief.md` walkthrough point 2, `docs/design/modules/02-analysis/brief.md`
- `apps/web/src/shell/router.tsx`, `useOpenAnalysis.ts`, `useArtifactOpen.ts` (the rail), `openedOnTheRight.ts`, `apps/web/src/pages/conversation/AnalysisPanel.tsx`, `AnalysisVersionView.tsx`, `ConversationSuggestions.tsx`, `apps/web/src/stores/page-analysis.ts` (`isPageOf`), `apps/web/src/services/assistant/index.ts`

## Requirement

Route `/library/:analysisId`, reached by picking a name in the Library or by its address.

- Right: the analysis in the artifact panel exactly as a conversation shows it (title, subtitle with version and "in the Library", data line, Visual / Source / History), at its newest version. It is shown although no conversation is open and whatever conversation made it: inside the Organization the web no longer treats an analysis of another conversation as missing, here and in a conversation.
- Left: the conversation column with no turns: heading "Ask about this analysis", line "Or say what to change. The page on the right updates as it is made.", and under it the suggestions read from `GET /turns/<madeInTurn>/suggestions` (up to three), drawn with the same part the conversation uses. When `madeInTurn` is null, the list is empty or the read fails: no suggestions, no message, no spinner. The composer is there.
- The menu is a rail, as when an analysis is open in a conversation. The top bar shows the analysis's title.
- No conversation is created by opening. Reloading the address shows the same.
- An id that does not exist, or an analysis not in the Library: the panel's existing "not found" state; the left column keeps the invitation without suggestions.
- Library stays the current entry of the menu.

## Acceptance

1. Picking a name in the Library opens `/library/<id>` with the analysis on the right and the invitation on the left.
2. The suggestions shown are exactly those of the turn that made the newest version; none are shown when there are none.
3. Opening creates no conversation (the Conversations list is unchanged).
4. An analysis made in one conversation shows in the panel of another conversation of the Organization when its address names it (`/conversations/<other>?analysis=<id>`).
5. The menu is a rail on `/library/<id>` and whole again on `/library`.
6. An unknown id shows the panel's not-found state.

## Constraints

- Reuse the conversation column, the artifact panel and the suggestions part; no second analysis viewer.
- Copy exactly as above; vocabulary of AGENTS.md rule 9.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- What sending does (ticket 03): until then the composer may be inert here.
- Generating suggestions. A waiting state for suggestions.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (those that pinned `isPageOf` refusing another conversation are changed and listed in the report).
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
