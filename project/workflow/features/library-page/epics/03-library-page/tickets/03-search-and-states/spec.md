# Ticket 03 · Search, more rows, and the four states

Feature: `library-page` · Epic: `03-library-page` · Size: M · Depends on: `02-library-list/02-search-and-paging`, `03-library-page/02-page-and-table`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10)
- `.agents/skills/ui/SKILL.md` ("same page in every state")
- `/home/andres/Helios/titration/.claude/workflow/features/library-page/brief.md` (decisions 5, 10 and the copy list)
- `docs/design/mockups/conversation-first/project/Library-Empty.dc.html`, `Library-No-Result.dc.html`, `Library-Loading.dc.html`, `Library-Error.dc.html` (epic 01)
- `apps/web/src/pages/conversations/ConversationsStates.tsx`, `ConversationsNoMatch.tsx`, `ConversationsPage.tsx` (`onNearEnd` → `loadMore`), `apps/web/src/stores/conversation-list.ts`
- The Library page and store of ticket 02

## Requirement

On `/library`:

- Search: a field with placeholder "Search by name, playbook or person" and the accessible name "Search the Library"; typing asks the service with `q` (debounced as the Conversations search is); matches in the name are highlighted; the counts follow the search; the search combines with the Analyses filter.
- More rows: the first stretch is 50 rows; scrolling near the end asks the next stretch with the cursor until `nextCursor` is null. No visible cap, no "load more" button.
- States, all on the same page with head, filters and search in place:
  - Empty (nothing saved, no search): counts 0; "Nothing saved yet" · "An analysis is listed here once you save it to the Library from its conversation."
  - No result (a search with no match): "Nothing in the Library matches this search" · "Nothing saved has “<text>” in its name, its playbook or its owner." · button "Clear search", which empties the field and brings the list back.
  - Loading (first read): the table head and skeleton rows; filters without counts.
  - Error (the read failed): "The Library could not be loaded" · "Something went wrong while reading the list." · button "Try again", which reads again.
- A failure while reading a further stretch keeps the rows already shown, as the Conversations page does.

## Acceptance

1. Typing part of a name leaves only the matching rows and the counts equal the matches.
2. Typing a text nothing matches shows the no-result state with that text quoted; Clear search restores the list and the counts.
3. With more than 50 saved analyses, the 51st appears after scrolling to the end (test with a faked service).
4. With nothing saved, the empty state shows (test).
5. While the first read is pending, skeleton rows show; when it fails, the error state shows and Try again reads again (tests).

## Constraints

- Library parts only (`ListSearch*`, `SearchHighlight`, `Empty*`, table skeleton); no new state beyond the four drawn.
- Copy exactly as above.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- An order control, a date filter, selection, rename, delete.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
