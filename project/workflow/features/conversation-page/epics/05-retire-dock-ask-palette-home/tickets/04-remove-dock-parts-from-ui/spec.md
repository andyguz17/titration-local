# Ticket 04 · Remove the dock parts from `@helios/ui`

Feature: `conversation-page` · Epic: `05-retire-dock-ask-palette-home` · Size: M · Depends on: `05-retire-dock-ask-palette-home/03-remove-home`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` ("Components from `@helios/ui`")
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` ("Areas touched": `packages/ui`)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/05-retire-dock-ask-palette-home/epic.md` ("Notes for the tickets") and `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/01-ui-parts/epic.md` (the parts this feature added, which stay)
- `AGENTS.md` (rules 2, 9, 13, 17, 20)
- `.agents/skills/ui/SKILL.md` ("Component library" with its component table, "Checks")
- `packages/ui/README.md` ("Assistant parts") and `docs/decisions/0012-helios-ui-component-library.md` (stories, fixtures and the fidelity check)
- `packages/ui/src/index.ts`, `packages/ui/package.json`
- In `packages/ui/src/components/`: `assistant-panel/`, `conversation-list/`, `ask-field/`, `command/`, `selection-ask/`, `attention-row/`, `upcoming-entry/`, `slash-menu/starters.tsx`, `chart/chart-mark-layer.tsx`, `topbar/`, `section/section.fixture.tsx`, `primitives/skeleton.tsx`, `primitives/skeleton.stories.tsx`, `list-detail/list-detail.fixture.tsx`, `list-detail/list-detail.stories.tsx`, `item/list-row.stories.tsx`

## Requirement

`@helios/ui` drops the parts that only the dock, the palette and Home used, with their stories, tests and fixtures. Everything the conversation pages and the remaining pages import stays. The library README and the component table of the `ui` skill list what exists.

Verified against the worktree before tickets 01 to 03 (the web users named here are files those tickets delete). Grep each name again over `apps/` and `packages/` at the time of the change; a part that still has an importer stays and the report says which.

| Part | Where | Users found | Outcome |
|---|---|---|---|
| `AssistantPanel`, `AssistantHeader`, `AssistantAllConversations`, `AssistantConversationTabs`, `AssistantConversationTab`, `AssistantTabClose`, `AssistantNewConversation`, `AssistantWiden`, `AssistantClose`, `AssistantBody`, `AssistantAbout`, the `AssistantWidth` type | `assistant-panel/assistant-panel.tsx` | `apps/web/src/shell/AssistantDock.tsx`, `AssistantTabs.tsx` | Go, with their cases in `assistant-panel.stories.tsx`, `assistant-panel.test.tsx` and `assistant-panel.fixture.tsx` |
| `AssistantUnavailable` | same file | `apps/web/src/shell/AssistantNotConnected.tsx`, which the conversation page reuses | Stays exported, with a story and its test |
| `AssistantTurn`, `AssistantQuestion`, `AssistantAnswer`, `AssistantTable`, `AssistantSources`, `Trace`, `TurnStatus` | `assistant-panel/assistant-turn.tsx`, `trace.tsx`, `turn-status.tsx` | The thread views of the conversation page; `proposal` and `source-line` fixtures | Stay |
| `AssistantStarters`, `AssistantStarter` | `assistant-panel/assistant-turn.tsx` | Today only `apps/web/src/shell/AssistantConversation.tsx` | Go if no file of `apps/web/src/` imports them after ticket 01; stay otherwise |
| `Starters`, `StartersTitle`, `StartersDescription`, `StartersList`, `StarterItem` | `slash-menu/starters.tsx` | `AssistantStarters`, and the fixture, stories and test of the slash menu | Not named by the notes; stay |
| `ConversationList`, `ConversationListSearch`, `ConversationListSection`, `ConversationListItem` | `conversation-list/` | `apps/web/src/shell/AllConversations.tsx` | The folder goes. (`item/list-row.stories.tsx` has a story of `ListRow` that is only named `ConversationList`; it does not import the part) |
| `AskField`, `AskFieldLabel`, `AskFieldShortcut` | `ask-field/` | No file of `apps/web/src/`; inside the library `topbar/topbar.fixture.tsx`, `topbar/topbar.stories.tsx`, `command/command.stories.tsx` | The folder goes; the topbar fixture and stories are drawn without it and the two comments of `topbar/topbar.tsx` that mention the Ask field are corrected |
| `Command`, `CommandDialog`, `CommandInput`, `CommandList`, `CommandEmpty`, `CommandGroup`, `CommandSeparator`, `CommandItem`, `CommandShortcut`, `CommandPaletteMeta`, `CommandPaletteAsk`, `CommandPaletteFooter` | `command/` | `apps/web/src/shell/Palette.tsx`, `PaletteSourceRows.tsx`, `PaletteShortcuts.tsx`; nothing else in the library (the slash menu does not use them) | The folder goes. The `cmdk` dependency of `packages/ui/package.json` is imported only there and goes with it (lockfile updated) |
| `SelectionToolbar`, `SelectionToolbarAction`, `ConversationMarker`, `SelectionMark` | `selection-ask/selection-ask.tsx` | `apps/web/src/shell/SelectionBar.tsx`, `ConversationsMarker.tsx`; `ConversationMarker` is also drawn by `list-detail/list-detail.fixture.tsx` and `list-detail.stories.tsx`; `SelectionMark` has no user outside its own stories, test and fixture | Go, with their stories, tests and fixture cases; the list-detail fixture and stories are drawn without the marker |
| `SelectionAsk` | same file | Inside the library: `chart/chart-mark-layer.tsx` draws it for the chart's own Ask on a selected mark (`onAsk`, `askLabel` of `Chart` and `ChartFromSpec`) | Stays, with the story and test that cover it: the notes keep what is still imported, and the chart's contract is not named by the epic |
| `AttentionRow`, `AttentionRowKind`, `AttentionRowBody`, `AttentionRowTitle`, `AttentionRowMeta`, `AttentionRowWhen`, `AttentionRowActions`, `AttentionRowAsk`, `AttentionRowSkeleton` | `attention-row/` | `apps/web/src/pages/home/NeedsYou.tsx`; inside the library `section/section.fixture.tsx` and `primitives/skeleton.stories.tsx` | The folder goes; the Section fixture and the skeleton story are drawn without it and the comment of `primitives/skeleton.tsx` that names the row is corrected |
| `UpcomingEntry`, `UpcomingEntryTime`, `UpcomingEntryTitle`, `UpcomingEntryNote` | `upcoming-entry/` | `apps/web/src/pages/home/ComingUp.tsx` only | The folder goes (not named one by one in the notes; it is a part only Home used) |
| `ContextChip`, `ContextChipRemove` | `context-chip/` | `composer/composer.tsx` inside the library | Stay |
| `Card*`, `MarginLayout`, `MarginAside`, `SectionHeader`, `SectionTitle`, `SectionCount`, `PageHeadLink`, `ListRowMeta`, `Attach` | their own folders | After tickets 01 to 03 no page may import some of them | Stay: they are general parts of the library, not parts of the dock, the palette or Home |

`apps/mvp` does not depend on `@helios/ui` (no import of it under `apps/mvp/`), so nothing is kept for the demo.

A fixture of a part that stays rebuilds a Design System preview (ADR 0012). Three of them draw a removed part: the topbar (the Ask field), the Section (attention rows) and the list and detail (the conversation marker). They are rewritten without it. If the fidelity run of one of them then fails against its preview, stop and report the ticket as blocked with the fixture's name; do not keep the removed part and do not loosen the check.

`packages/ui/src/index.ts` loses the export lines of the folders that go. `packages/ui/README.md` ("Assistant parts" opens with "The Assistant panel is built from `AssistantPanel` and its parts…") and the component table of `.agents/skills/ui/SKILL.md` (the rows that list `Command*` and `CommandDialog`, `AskField`, `AttentionRow*` and `UpcomingEntry*`, `AssistantPanel*`, `ConversationList*`, `SelectionToolbar`) name only what exists after this ticket, including the parts epic 01 added.

## Acceptance

1. The built library exports none of `AssistantConversationTabs`, `AssistantAllConversations`, `AssistantWiden`, `ConversationListItem`, `AskFieldShortcut`, `CommandDialog`, `CommandPaletteAsk`, `SelectionToolbarAction`, `ConversationMarker`, `AttentionRowAsk`, `AttentionRowSkeleton`, `UpcomingEntryTime`.
2. The built library still exports `Composer`, `ComposerStop`, `SlashMenu`, `Trace`, `AssistantTurn`, `AssistantQuestion`, `AssistantAnswer`, `TurnStatus`, `RichText`, `SplitConversation` and `AssistantUnavailable`.
3. `packages/ui/README.md` does not name `AssistantPanel`, `ConversationList`, `AskField`, `CommandDialog`, `SelectionToolbar`, `AttentionRow` or `UpcomingEntry`, and still names `Composer`, `SlashMenu` and `Trace`.
4. The component table of `.agents/skills/ui/SKILL.md` lists none of `AssistantPanel*`, `ConversationList*`, `AskField`, `Command*`, `CommandDialog`, `SelectionToolbar`, `AttentionRow*`, `UpcomingEntry*` as library parts, and still lists `Composer*` and `SlashMenu*`.
5. `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
6. `pnpm --filter @titration/web check` is green: the web imports nothing that was removed.

## Constraints

- AGENTS.md rules 2, 9, 13 and 20: grep every name over `apps/` and `packages/` before deleting it; stories, tests and fixtures of a removed part go in this change; no re-export kept "for later", no deprecated alias, no commented-out code; comments that name a removed part are corrected. The report lists every folder and export removed and every listed part that stayed, with its importer.
- Remove only what has no user left. Nothing the conversation pages use changes: the parts of epic 01 (the orb, the Start composer and starter tiles, suggestions, the in-product link of `RichText`, the thread status line, the waiting message), `Composer*`, `SlashMenu*`, `Split*`, `Trace`, `TurnStatus`, `Plan*`, `Proposal*`, `Attach*`, `NoticeBar`.
- The theme contract and the tokens do not change; a class or token of the theme that only a removed part used is left to the Design System fold of pending row 232.
- The Design System files under `docs/design/mockups/design-system/` are not edited.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The chart's Ask on a selected mark (`onAsk`, `askLabel`, the mark layer) and the chart spec: not named by this feature.
- Any change in `apps/web` beyond what `check` demands; the web's files were removed by tickets 01 to 03.
- `apps/web/README.md`, `ROADMAP.md` and `docs/design/01-design-system.md`: `05-retire-dock-ask-palette-home/05-roadmap-and-design-system`.
- Folding the `cv-*` styles of the conversation-first artboards into the Design System (pending row 232).

## Definition of done

- The tests of what stays pass; the tests, stories and fixtures of what was removed are gone.
- `pnpm --filter @helios/ui check`, `pnpm --filter @helios/ui test` and `pnpm --filter @helios/ui build` are green, and the fidelity run of the fixtures this ticket edits is green.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched, the folders deleted and the parts that stayed.
