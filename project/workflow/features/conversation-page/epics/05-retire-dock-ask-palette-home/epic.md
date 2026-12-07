# Epic 05 · Retire the dock, the Ask bar, the palette and Home

Feature: `conversation-page` · Status: see `state.json`

## Goal

The Assistant lives in the conversation and nowhere else. No page has a panel on the side, an Ask bar or a command palette; Home is gone; the pages of the earlier design still open by address, without Assistant controls. The code, the library, the service and the documents no longer carry what was removed.

## Why this is one testable unit

Someone walks the product: the menu, a few addresses typed by hand, a few key presses. What must not be there is checked by its absence on screen, and the removed endpoints by their answer.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py conversation-page up
```

Open: http://localhost:5474. Ready when: the greeting and the composer show.

## Scenarios

### S1 · No dock, no Ask bar, no palette

- Given: any page of the product (`/`, a conversation, `/tasks`, `/data/sources`)
- When: the person looks for the Assistant and presses Ctrl K, Ctrl J, Ctrl I and `?`
- Then: there is no panel on the side, no Ask field in the top bar and nothing opens with those keys; New conversation in the menu is the way in; the person's menu has no "Keyboard shortcuts"

### S2 · The earlier pages open without the Assistant

- Given: the address `/analyses` typed by hand, then an analysis opened from it (create one with "New analysis" if the list is empty), then `/reports` and `/tasks`
- When: the person looks at each page
- Then: each page opens inside the frame; none shows Ask, "Ask to add", "Fix this problem", "Describe it to the Assistant", "Draft with Assistant", "Ask about it", "Do it with the assistant", "Open the Conversation" or a `✦` marker; selecting text or a chart point shows no Ask toolbar

### S3 · Home is gone

- Given: the stack up
- When: the person opens `/` and presses `g` then `h`; then sends `GET http://localhost:5462/home/recent` and `GET http://localhost:5462/home/upcoming` with the `X-Organization-Id` header, then `GET http://localhost:5462/home/sources` and `GET http://localhost:5462/home/attention`
- Then: `/` is Start and no page shows "Needs you", "Pick up" or "Coming up"; the keys do nothing; the first two requests answer 404; the last two answer as before (200, or the documented 503 for the data line when no data was received)

### S4 · The documents say so

- Given: the repository at the feature's branch
- When: the person reads `ROADMAP.md`, `apps/web/README.md`, `packages/ui/README.md` and `docs/design/01-design-system.md`
- Then: the roadmap lists the conversation page as shipped with its pull request and marks the dock, the palette, Home and the Assistant on Home as retired by it; the READMEs do not describe a dock, a palette or a Home page; the design system no longer says the Assistant's glyph never animates

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-remove-dock-and-palette` | L | `04-the-whole-answer/03-queue-and-send-now` | The dock, its tabs, its list, the selection bar and selection ask, the conversation markers, the palette with the Ask bar, the palette store and the shortcuts Mod+K, Mod+J, Mod+I, `g` keys and `?` leave `apps/web` |
| `02-remove-assistant-controls-on-earlier-pages` | M | `01-remove-dock-and-palette` | Analyses, Reports and Tasks lose their Assistant controls, the Describe flow and their page client tools; the pages keep opening |
| `03-remove-home` | M | `02-remove-assistant-controls-on-earlier-pages` | The Home page and its store leave the web; `GET /home/recent` and `GET /home/upcoming` leave the Titration service; shared helpers move to where they are used |
| `04-remove-dock-parts-from-ui` | M | `03-remove-home` | `@helios/ui` drops the parts only the dock, the palette and Home used; the `ui` skill table and the library README follow |
| `05-roadmap-and-design-system` | S | `04-remove-dock-parts-from-ui` | `ROADMAP.md`, the web README, the design-system line about the glyph, the Shell and Conversation module documents |

## Notes for the tickets

- AGENTS.md rules 2, 13 and 20 drive this epic: find every caller before deleting (`grep` across the repo), delete the tests of what is removed in the same change, leave no compatibility path, no flag and no commented-out code, and list what was deleted in the report so the pull request's "Side effects checked" can group it.
- `01-remove-dock-and-palette` (in `apps/web/src/shell/` unless said): `AssistantDock.tsx`, `AssistantTabs.tsx`, `AllConversations.tsx`, the dock-only parts of `AssistantConversation.tsx` and `AssistantComposer.tsx` that the page does not use, `Palette.tsx`, `PaletteSourceRows.tsx`, `PaletteShortcuts.tsx`, `stores/palette.ts`, the `paletteSource` registration in `router.tsx` and `pages/tasks/paletteSource.ts`, `SelectionBar.tsx`, `askAboutSelection.ts`, `useTextSelection.ts`, `stores/selection.ts`, `selection.types.ts`, `ConversationsMarker.tsx`, `useConversationCounts.ts`; in `Shell.tsx` the three mounts; in `shortcuts.ts` and `shortcut-list.ts` everything but Mod+N and Mod+B; "Keyboard shortcuts" in `UserMenu.tsx`; the store actions only they used (`openDock`, tabs, `showAll`, `startAsking`, `askAbout`, `draftHere`, `askHere`, `showConversationsAbout`) and the `titration.assistant.dock.*` storage key; the `selection` part of the turn context sent by the web (the service keeps accepting it as optional; nothing is changed there). The "Reconnecting to the Assistant…" notice bar stays. The `VITE_ASSISTANT_ENABLED` flag keeps gating whether the Assistant is used: with it off, Start still renders and sending shows the not-connected line.
- `02-remove-assistant-controls-on-earlier-pages`: the consumers listed in the code exploration: Analyses (`AnalysisHead.tsx` Ask, `BlockDetail.tsx` "Ask to add" and "Fix this problem", `DescribeDetail.tsx`, `SelectableChart.tsx` selection ask, markers in `AnalysisDocument.tsx` and `BlockList.tsx`, `askedBlock.ts`, `useAnalysisClientTools.ts`, `analysis-tools.ts`, `analysis-run-tools.ts`, `stores/assistant.handover.ts`), Reports (`ReportHead.tsx`, `ReportsLanding.tsx`, `DraftWithAssistant.tsx`, `PlacedFromTheRun.tsx` "Ask about it", `report-selection.ts`, `writingSection.ts`, `useReportClientTools.ts`, `report-tools.ts`, markers), Tasks (`TasksLanding.tsx` Ask and "Ask to add", `TaskDetail.tsx` "Open the Conversation" and "Do it with the assistant", `useOpenableConversation.ts`). `/analyses/new?start=describe` and the Describe flow are removed; "New analysis" stays. The pages must still open and their own actions (run, save, edit by hand) must still work. Page guides and commands of those pages in the Assistant service are not touched (they are harmless without a caller and leave with the pages, row 245).
- `03-remove-home`: `apps/web/src/pages/home/` (everything not already moved by `03-start-and-conversation-page/03-start-page`), `stores/home.ts` and `services/home/` except the data-line read that Start uses; `formatWhen` and `formatAge` move next to Tasks; the `Section` and `HttpError` types move to a shared place of the stores; `SourcesNavigation.test.tsx` loses its Home part. In `services/titration`: `GET /home/recent` and `GET /home/upcoming` with `ListRecentItems*`, `ListUpcoming*`, their readers and tests; `pnpm --filter @titration/titration build` regenerates `openapi/titration.json`, and the web's generated types follow (`pnpm --filter @titration/web test` runs generate). `GET /home/sources`, `GET /home/attention`, `GET /organization/clock` and the MCP tools stay.
- `04-remove-dock-parts-from-ui`: remove only what has no user left after tickets 01 to 03: `AssistantPanel` and its header, tabs and body parts, `ConversationList`, `AskField`, `CommandPaletteAsk` and the `Command*` parts if nothing else uses them, `SelectionAsk`, `ConversationMarker`, `AttentionRowAsk` and the attention row, `AssistantStarters`/`AssistantStarter` if the page does not use them. Check each with a grep over `apps/` and `packages/` before deleting; keep anything `apps/mvp` or another page still imports. Stories, tests and fixtures of removed parts go with them; `packages/ui/README.md` and the component table of `.agents/skills/ui/SKILL.md` list what exists.
- `05-roadmap-and-design-system`: `ROADMAP.md` per its own "How this document is kept": a Shipped line for the conversation page with the date and the pull request number left as `#NN` for the committer to fill, the lines of the frame's palette (#6), the dock (#13), the Home page (#18) and the Assistant on Home (#222) marked retired by it, "Last updated". `docs/design/01-design-system.md` line about the glyph: it breathes on Start and while the Assistant works, and is still under reduced motion. `apps/web/README.md`: sections "Assistant dock", the `palette` store row and `pages/home/` replaced by the conversation pages. No change to `docs/modules/01-conversation/README.md` status (the committer marks `built (#PR)`).
- Validation: tickets 01 to 03 against the stack of slot 3 (browser and `curl`); 04 and 05 offline (greps over the worktree for names that must be gone, and the check, test and build commands). A step that types an address by hand uses the web port 5474; a step against the Titration service uses 5462 with `X-Organization-Id`.
