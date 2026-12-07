# Ticket 01 · Remove the dock and the palette

Feature: `conversation-page` · Epic: `05-retire-dock-ask-palette-home` · Size: L · Depends on: `04-the-whole-answer/03-queue-and-send-now`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Scope": Retiring; scenario S6)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Settled by logic": Keyboard shortcuts, Routes; "Scope": Removal)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/05-retire-dock-ask-palette-home/epic.md` (scenario S1, "Notes for the tickets")
- `AGENTS.md` (rules 2, 9, 13, 18, 20)
- `.agents/skills/ui/SKILL.md` ("Checks") and `.agents/skills/backend/SKILL.md` (the procedure of rule 2: find every caller first)
- `apps/web/README.md` ("Layers", "Stores") and `apps/web/src/shell/boundary.test.ts`
- `docs/design/05-pending.md` row 242
- In `apps/web/src/shell/`: `Shell.tsx`, `shortcuts.ts`, `shortcut-list.ts`, `UserMenu.tsx`, `router.tsx`, `AssistantDock.tsx`, `AssistantTabs.tsx`, `AllConversations.tsx`, `AssistantConversation.tsx`, `AssistantComposer.tsx`, `Palette.tsx`, `PaletteSourceRows.tsx`, `PaletteShortcuts.tsx`, `SelectionBar.tsx`, `askAboutSelection.ts`, `useTextSelection.ts`, `ConversationsMarker.tsx`, `useConversationCounts.ts`
- `apps/web/src/stores/assistant.ts`, `assistant.types.ts`, `assistant.persist.ts`, `palette.ts`, `selection.ts`, `selection.types.ts`
- `apps/web/src/pages/tasks/paletteSource.ts`, `apps/web/src/pages/tasks/routes.tsx`
- `apps/web/src/pages/conversation/` (written by epics 03 and 04): what the conversation pages import is what stays

## Requirement

The Assistant lives in the conversation pages and nowhere else. The dock, its tabs, its list of all conversations, the selection bar, the command palette with its Ask bar and the shortcuts that opened them leave `apps/web`. Start, the conversation page, New conversation (menu and Ctrl N), Recent and Ctrl B keep working exactly as epics 03 and 04 left them.

Removed here (every path verified in the worktree; relative to `apps/web/src/`):

| What | Files | Users found (grep over `apps/`, `packages/`, `services/`) |
|---|---|---|
| The dock | `shell/AssistantDock.tsx`, `AssistantDock.test.tsx`, `AssistantTabs.tsx`, `AllConversations.tsx`, `AllConversations.test.tsx`; its mount in `shell/Shell.tsx` | Only `Shell.tsx` and each other |
| The palette and the Ask bar | `shell/Palette.tsx`, `Palette.test.tsx`, `Palette.tasks.test.tsx`, `PaletteSourceRows.tsx`, `PaletteShortcuts.tsx`; `stores/palette.ts`, `palette.test.ts`; its mount in `Shell.tsx` | `Shell.tsx`, `UserMenu.tsx`, `router.tsx`, `shortcuts.ts`, `pages/tasks/paletteSource.ts`, and the tests `AssistantDeferral.test.tsx`, `UserMenu.test.tsx`, `shortcuts.test.ts` |
| "task: …" in the Ask bar | `pages/tasks/paletteSource.ts`; the `paletteSource` member in `pages/tasks/routes.tsx`; the `PageRoute.paletteSource` type and the registration loop in `shell/router.tsx` | Only those |
| The selection bar | `shell/SelectionBar.tsx`, `SelectionBar.test.tsx`; its mount in `Shell.tsx` | Only `Shell.tsx` |
| The list of shortcuts | `shell/shortcut-list.ts`, `shortcut-list.test.tsx` | Only `PaletteShortcuts.tsx`: with the palette gone nothing reads the list, so the file goes whole (pending row 242 decides where a list lives later) |
| Shortcuts | In `shell/shortcuts.ts`: Mod+K, Mod+J, Mod+I, the `g` sequences (`GO_TO`, the sequence window) and `?`. Mod+N and Mod+B stay. `shortcuts.test.ts` follows | `Shell.tsx` installs them; `AppSidebar.test.tsx` and `pages/analyses/AnalysisChartSelection.test.tsx` call `installShortcuts` |
| "Keyboard shortcuts" | The item and its `?` hint in `shell/UserMenu.tsx`; `UserMenu.test.tsx` follows | n/a |
| Dock state of the store | In `stores/assistant.ts` and `assistant.types.ts`: `open`, `width` (`DockWidth`), `openTabs`, `activeId` as a dock notion, `listFocus`, `toggleDock`, `closeDock`, `setWidth`, `closeTab`, `showAll`, `clearListFocus`, `composerRequest` and `clearComposerRequest` when only the dock composer reads them, and the persisted key that starts with `titration.assistant.dock.` (one per Organization) with `stores/assistant.persist.ts` and `assistant.persist.test.ts` when nothing else is persisted | Dock files, `Palette.tsx`, `shortcuts.ts`, the store's own tests |
| Dock-only parts of the conversation views | In `shell/AssistantConversation.tsx` and `shell/AssistantComposer.tsx`: whatever `pages/conversation/` does not import (the "Ask about this page" starters of an empty dock conversation, the selection titles, the chip that names the page ("On …") and the selection chip). A file the conversation pages do not import at all is deleted with its tests (`AssistantComposer.test.tsx`, `AssistantConversation.isolation.test.tsx`, `AssistantStarters.test.tsx`, `AssistantFollow.test.tsx`, `AssistantDeferral.test.tsx`, `AssistantUnavailable.test.tsx`: each is deleted or rewritten against the conversation page, by what it guards under rule 20) | Check with grep at the time of the change; epics 03 and 04 decide what the page imports |

The notes of the epic also list the names below for this ticket. Each still has a caller in a page that tickets 02 and 03 own, so it cannot be deleted here without doing their work. For each one: remove its shell side here (the mount, the shortcut, the dock and palette callers) and leave the file or the action as it is, compiling, never replaced by a stub. It leaves in the ticket that removes its last caller, and the report of this ticket names every one left behind.

| Name | Callers that keep it alive after this ticket |
|---|---|
| `shell/askAboutSelection.ts` | `pages/analyses/SelectableChart.tsx`, `pages/reports/PlacedFromTheRun.tsx` (ticket 02) |
| `shell/useTextSelection.ts` | `pages/analyses/AnalysisDocument.tsx`, `BlockDetail.tsx`, `pages/reports/ReportDocument.tsx`, `SectionDetail.tsx` (ticket 02) |
| `stores/selection.ts`, `selection.types.ts`, `selection.test.ts` | The two files above, `pages/reports/report-selection.ts` (ticket 02), `pages/home/attention-row-selection.ts` (ticket 03), `stores/assistant.ts` |
| `shell/ConversationsMarker.tsx`, `shell/useConversationCounts.ts` | `pages/analyses/AnalysisDocument.tsx`, `BlockList.tsx`, `pages/reports/ReportDocument.tsx`, `SectionList.tsx` (ticket 02) |
| Store actions `openDock`, `startAsking`, `askAbout`, `draftHere`, `askHere`, `showConversationsAbout`, `detachSelection` and the `selection` a Conversation carries into the turn context | `openDock`: `pages/tasks/TasksLanding.tsx`, `useOpenableConversation.ts`. `startAsking`: Analyses, Reports and Tasks heads and details (ticket 02), `pages/home/HomeAskButton.tsx` (ticket 03). `askAbout`: `askAboutSelection.ts`, `pages/home/NeedsYou.tsx`. `draftHere`: `pages/analyses/BlockDetail.tsx`, `DescribeDetail.tsx`. `askHere`: `pages/reports/DraftWithAssistant.tsx`. `showConversationsAbout`: `ConversationsMarker.tsx` |

An action in that last row that turns out to have no caller left once the dock and the palette are gone (check with grep) is deleted here with its tests.

`apps/mvp` has files with the same names (`AssistantDock`, `Palette`, a selection store). They are the demo's own copies, import nothing from `apps/web` and are not touched.

## Acceptance

1. On `/`, on a conversation page, on `/tasks` and on `/data/sources` there is no panel on the side, no Ask field in the top bar and no selection bar.
2. Ctrl K, Ctrl J, Ctrl I and `?` open nothing and change no address on any page.
3. `g` followed by `h`, `a` or `r` changes no address.
4. Ctrl N still leads to `/` and Ctrl B still collapses and expands the menu.
5. The person's menu shows the name, the access lines and Sign out, and no "Keyboard shortcuts".
6. New conversation in the menu shows Start; sending a message from Start opens the conversation page (`/conversations/` and its id) with the thread and the composer in the page.
7. After using the product, the browser's storage for the site holds no key that starts with `titration.assistant.dock`.

## Constraints

- AGENTS.md rules 2, 9, 13 and 20: grep every name before deleting it; the tests of what is removed are deleted in this change; no compatibility path, no flag, no stub, no commented-out code; comments and README lines that describe a removed thing in a file this ticket edits are corrected. The report lists every file deleted and every name left for tickets 02 and 03, so the pull request's "Side effects checked" can group them.
- The "Reconnecting to the Assistant…" notice bar of `Shell.tsx` stays.
- `VITE_ASSISTANT_ENABLED` keeps gating whether the Assistant is used: with it off, Start still renders and sending shows the not-connected line. The web's tests keep one that says so.
- The service is not changed: it keeps accepting `selection` in a turn's context as optional.
- `useShellClientTools` (`navigate`, `describe_page`), `useTasksCameFrom`, the thread views the conversation page reuses (`AssistantTrace`, `AssistantConfirmation`, `AssistantPlanSteps`, `AssistantQuestionView`, `AssistantTurnStatus`, `AssistantAnswerView`, `AssistantTurnDocuments`, `AssistantSlashMenu`, `AssistantNotConnected`, `useFollowEnd`, `slashCommands.ts`), `RecentConversations.tsx` and the store's `ask`, `stop`, `decide`, `answer`, `retry`, `continuePlan`, `loadConversations`, `loadCatalog`, the queue and the resume after a reload stay.
- The pages of the earlier design keep opening by address (`/analyses`, `/reports`, `/tasks`, `/cds-hooks`, `/data/*`, `/explore/*`, `/admin/credentials`).
- Only `shell/` imports `react-router` (`boundary.test.ts` stays green).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Assistant controls inside Analyses, Reports and Tasks, the Describe flow and the page client tools: `05-retire-dock-ask-palette-home/02-remove-assistant-controls-on-earlier-pages`.
- The Home page, its store and its endpoints: `05-retire-dock-ask-palette-home/03-remove-home`.
- Parts of `@helios/ui` (`AssistantPanel`, `CommandDialog`, `SelectionToolbar` and the rest): `05-retire-dock-ask-palette-home/04-remove-dock-parts-from-ui`.
- `apps/web/README.md` sections about the dock and the palette store, and `ROADMAP.md`: `05-retire-dock-ask-palette-home/05-roadmap-and-design-system`.
- A new home for the list of shortcuts (pending row 242). The list of conversations and See all (`conversations-page`).

## Definition of done

- The tests of what stays pass; the tests of what was removed are gone.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched, the files deleted and the names left for tickets 02 and 03.
