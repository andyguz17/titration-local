# Assistant panel

Slug: `assistant-panel` · Created: 2026-10-20 · Branch: `feat/assistant-panel` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-panel`

## Request

`/analyze assistant-panel`, the feature brief `docs/modules/00-shell/assistant-panel/brief.md` (Shell, roadmap SH-3, SH-8, phase 1.1).

## Understanding

The Assistant gets its place in the application: a panel docked on the right that opens and closes from anywhere, holds one conversation at a time with tabs for the open ones, and lists every conversation when none is open. A person can start a conversation, ask a question and see it kept; because nothing answers yet, the panel says the Assistant is not connected. Conversations survive a reload. Answers, when they come, read like a document (headings, lists, tables, coloured code, links, the sources line), and that rendering already exists in the component library, visible in Storybook.

## Scope

In:
- The dock in the Shell: opened from the palette's Ask row and with ⌘J (Ctrl+J), Make wider, Close, tabs, New conversation, tab close (×).
- All conversations list inside the panel: search, sections "On this page" and "Elsewhere", rows with title, last activity and origin, empty state, footnote.
- History in the browser per Organization, the latest 50, surviving a reload together with open tabs, active tab, dock open and width.
- Composer with the page context chip and Send; the question becomes the first turn; the unavailable explanation under it.
- `sendTurn` in `apps/web/src/services/assistant/` as the single entry point, returning the unavailable result.
- A rich text component in `packages/ui` (Markdown, sanitized HTML, `CodeBlock` for fences, `Table` for tables, links in a new tab) and its use in the answer with the sources line, shown in a Storybook story.

Out:
- Any request to the assistant service, streaming, Stop, "Connecting": `assistant-connection`.
- Slash menu and starters: `assistant-connection`.
- Ask about a selection (⌘I), ✦ N markers, a selected item in the context chip: `assistant-selection-ask`.
- Proposals and plans in the conversation: drawn by Analysis.
- Deleting or renaming a conversation: not drawn.
- Server-side history and audit: `assistant-connection` and Admin.
- A demo conversation seeded in the app.
- Client-side logging of any kind (question text may hold protected health information).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What opens the panel? | The topbar Ask field keeps opening the palette. The palette's Ask row opens the panel with a new conversation and sends the typed text as its first question; with empty text it only opens the panel. ⌘J (Ctrl+J) toggles the panel. Scenario S1 of the feature brief reads "Ask in the palette" | Keeps the designed and built Shell behaviour; the ⌘J shortcut is already listed in the shortcuts mode |
| 2 | Which libraries render answers, and is HTML allowed? | `react-markdown` + `remark-gfm` + `rehype-raw` + `rehype-sanitize` with a short allow-list; fences render through `CodeBlock` (Shiki), tables through `Table`; links get `target="_blank"` and `rel="noopener noreferrer"`. The four dependencies are added to `packages/ui` and stated in ADR 0012 | React elements, no innerHTML; reuses the library's own code and table parts; HTML is allowed but sanitized as the brief asks |
| 3 | How much history, and what survives a reload? | The latest 50 conversations per Organization by last activity; above 50 the oldest is dropped, never one open as a tab. A reload keeps conversations, open tabs, active tab, dock open or closed and width (normal or wider) | "Same state when you come back"; a bound keeps browser storage from filling and failing silently |
| 4 | How much of the All conversations list now? | Search "Search conversations" filtering by title; sections "On this page" (started on the current page) and "Elsewhere"; rows with title, when ("open · 09:42" for open tabs, otherwise "2 d", "1 w") and meta "<origin page> · N messages" | Follows the artboard; "On this page" adapts "On this analysis" to every page (pending row 68) |
| 5 | Undrawn copy | Empty list: "No conversations yet" · "Ask about the page you are on and the conversation appears here." Unavailable: "The Assistant is not connected yet. Your question is kept in this conversation." Title: "New conversation" until the first question, then its first words cut at 40 characters with "…". Footnote: "Conversations are kept in this browser for each Organization, the latest 50." Composer placeholder: "Ask about this page" (the library default advertises "/" and "@", both out of scope) | Proposed and recorded as pending rows 64 to 67 so design confirms them |
| 6 | How is rich text verified without a live Assistant? | A Storybook story "Assistant answer · rich text" in `packages/ui` (port 6006) with heading, list, table, SQL fence, link, sources line and a `<script>` attempt that must not appear. In the app only the question and the unavailable state are checked | No demo code enters the product |
| — | Given by the repo | Library names are the real exports (`AssistantPanel`, `AssistantHeader`, `AssistantAnswer`, `ConversationList`…), not the longer names of the feature brief. Layering page → store (zustand) → service (ADR 0013). Vocabulary from pending row 42 overrides the artboards' "chat". Organization is keyed by `useSessionStore().organization.name` until an id exists. The context chip names the current page only. Tab × closes the tab; the conversation stays in the list. Validation runs on port 5184 | AGENTS.md rules 9, 10; ADR 0003, 0012, 0013; `.agents/skills/ui/SKILL.md` |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `apps/web` | Assistant store, assistant service, dock in the Shell, palette hand-off | `docs/modules/00-shell/assistant-panel/brief.md`, `docs/design/modules/00-shell/brief.md`, `docs/decisions/0013-web-app-architecture.md`, `apps/web/README.md`, `.agents/skills/ui/SKILL.md` |
| `packages/ui` | Rich text component, answer story, dependency note | `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/src/components/assistant-panel/`, `packages/ui/src/components/code-editor/code-block.tsx`, `packages/ui/src/components/table/table.tsx` |
| `docs/design/05-pending.md` | Rows 64 to 68 | that file |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-dock-and-list` | The panel opens and closes, widens, shows All conversations (empty, search, sections, footnote) and remembers open and width across a reload | 3 |
| `02-ask-and-unavailable` | New conversation, ask, see "not connected yet", switch and close tabs, reload to the same state, ask from the palette | 4 |
| `03-rich-text-answers` | Answers render as a document with their sources line, verified in Storybook, and the panel uses the same rendering | 2 |

## Design gaps recorded

Rows 64 to 68 of `docs/design/05-pending.md` (committed on `feat/assistant-panel`): empty list copy (64), unavailable copy (65), new conversation title (66), list footnote (67), "On this page" section name (68).

## Open questions

None. The briefing does not end with open questions.
