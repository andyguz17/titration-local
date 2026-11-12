# Ticket 03 · Selection starters in the Conversation

Feature: `assistant-selection-ask` · Epic: `02-selection-context-and-starters` · Size: M · Depends on: `02-selection-context-and-starters/01-turn-selection-contract`, `02-selection-context-and-starters/02-selection-starters-catalog`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-selection-ask/brief.md` (decisions 3, 5, 6)
- `docs/design/mockups/shell/Select-Text.dc.html`: the empty Conversation (title, one line, four starters)
- `docs/modules/00-shell/assistant-connection/brief.md`, "States" (Empty: the starters from the catalog)
- `AGENTS.md` (rules 1, 2, 8, 9, 10, 12)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/shell/AssistantConversation.tsx` (`AssistantEmptyStarters`, title "Ask about this page"), `apps/web/src/shell/AssistantStarters.test.tsx`, `apps/web/src/shell/AssistantComposer.tsx` (`loadCatalog` on open, slash menu from `catalog[page.kind]`)
- `apps/web/src/stores/assistant.ts` (`loadCatalog`, `catalog`), `apps/web/src/services/assistant/index.ts` (`getCatalog`), `apps/web/src/services/assistant/assistant.contract.ts`
- `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (`AssistantStarters` props `title`, `description`, `listLabel`)

## Requirement

The empty Conversation opened from a selection shows the selection's starters.

- `getCatalog(page, selectionKind?)` adds `&selection=<kind>` when given. The store caches catalog entries by `page kind` plus `selection kind` (key `"<page>"` or `"<page>:<selection>"`), loads the entry for the active Conversation's page and selection when the dock opens or the active Conversation changes, and keeps the plain page entry for Conversations without a selection.
- The empty state (a Conversation with zero turns) of a Conversation with a selection reads: title "Ask about the selected text" for kind `text`, "Ask about this point" for kind `chart-point`, and "Ask about the selection" for any other kind; description "Answers stay here."; then the starters of the `(page, selection)` catalog entry. Because the service already falls back to the page's starters for an unknown kind, the web shows whatever `starters` the entry has.
- Clicking a starter sends its text with the starter's command and the Conversation's selection (ticket 01 made `askHere` carry it).
- The slash menu of a Conversation with a selection lists the `(page, selection)` entry's `commands`, so `/explain-passage` is available there and not in a Conversation without a selection.
- Removing the chip (`detachSelection`) switches the empty state back to the page's title and starters and the slash menu to the page's commands.
- Unavailable and connecting states are unchanged (`assistant-connection`): when the catalog entry is unavailable, the same copy as today.

## Acceptance

1. Given the active Conversation has selection kind `text` on page kind `analysis-document` and the catalog entry `analysis-document:text` is loaded, when the Conversation renders with no turn, then the title reads "Ask about the selected text", the description "Answers stay here.", and the list has the entry's starters in order.
2. Given kind `chart-point`, then the title reads "Ask about this point"; given kind `table-row`, "Ask about the selection".
3. Given the dock opens on such a Conversation, when the catalog is requested, then the request is `GET /catalog?page=analysis-document&selection=text` once; a Conversation without a selection requests `GET /catalog?page=analysis-document` as today.
4. Given a starter is clicked, then the turn sent has that text, the starter's command and `context.selection`.
5. Given the chip is removed, then the empty state reads "Ask about this page" with the page's starters and the slash menu lists the page's commands only.
6. `pnpm --filter @titration/web test` passes with tests whose titles contain `selection starters`; `check` is green.

## Constraints

- `AssistantStarters` from `@helios/ui` with `title` and `description`; no new component.
- Copy exactly as decision 5; never "chat"; sentence case.
- Do not change the service.

## Out of scope

- The marker (epic 04). Chart point registration (epic 03). Any Admin surface.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
