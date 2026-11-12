# Assistant selection ask

Slug: `assistant-selection-ask` · Created: 2026-10-26 · Branch: `feat/assistant-selection-ask` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-selection-ask`

## Request

`docs/modules/00-shell/assistant-selection-ask/brief.md` (feature brief, roadmap SH-9, phase 1.2):

> Selecting something on a page (text, a chart, a block) shows a small bar with "✦ Ask ⌘I". Choosing it opens the Assistant with the selection as context and starters that fit its kind. Blocks that already have conversations show a "✦ N" marker that opens them. Later, the same bar carries Comment and Assign (pending row 41), so it is built as a bar with slots.

Andy, in the briefing: "this is the magic cursor: it must not be only for predefined things but let us put any component of the screen into context; every selection has Ask, not every selection has the richer features (Comment, Assign)".

## Understanding

A person reading an analysis selects a sentence of a commentary block, or clicks a point of a chart, and a small bar appears right under the selection with "Ask" and the shortcut. Clicking it or pressing the shortcut opens the Assistant on a new Conversation whose composer says what it is about ("On Selected text", "On W13 · 19.9%") and offers four starters that fit that kind of selection. The Assistant receives the selection (kind, block id, label, excerpt) with every turn and can read the rest of the block itself. A block that has Conversations started this way shows "✦ N" in the Editor list and in the Document; clicking it opens All conversations grouped so those N come first. The mechanism is a registry any page can write to, so Report and the other Analysis kinds plug in later without touching the bar.

## Scope

In:
- A selection registry in the web app: the current selection (kind, id, label, excerpt, anchor) and, per kind, which slots of the bar it admits (Ask always; Comment and Assign flags for Tasks).
- Text selections inside commentary blocks on the Analysis Document and the Editor's block detail register themselves.
- Chart point selections on every chart output of an analysis register themselves; the chart's own ring, label and Ask come from `@helios/ui`.
- The bar ("✦ Ask" plus the platform shortcut) anchored under the selection; ⌘I (Ctrl+I on Windows) does the same as clicking Ask.
- The Conversation opened from a selection carries it: composer chip with ×, tab title before the first turn, `context.selection` on every turn, stored by the service and exposed in each Conversation summary.
- Starters per selection kind from the service catalog (`GET /catalog?page=…&selection=…`), seeded for `text` and `chart-point`; a kind without its own starters gets the page's.
- The "✦ N" marker on Editor block rows and Document section heads, filled while the open Conversation is about that block; clicking it opens All conversations grouped "On <block title> N / Elsewhere N".
- Everything hidden when the Assistant is disabled (`VITE_ASSISTANT_ENABLED` false, pending row 86).

Out:
- Comment and Assign slots: Tasks (pending row 41). The registry only carries the flags.
- Table row or cell and whole-block selections, and Report kinds: `analysis-assistant-part-2` and `report-assistant` register them.
- Viewer role behaviour: `viewer-shell`; the user is fixed to an editor today.
- An Admin page for the selection starters: Admin (pending row 131).
- Changes to how the Assistant answers a starter (plans, unsaved changes): the harness; this feature only sends the text and the selection.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Does chart point selection belong in this feature? | Yes, as its own epic. The same mechanism must later select a chart or a component of Reports | Both kinds are drawn in the Shell (Select-Text, Select-Chart); the library already selects points and draws the ring, so the cost is the web wiring |
| 2 | Where do the starters per selection kind live? | In the service catalog, with a selection-kind dimension (`selections` on a command, `selection` query parameter). The web registers only the kind and its id | One source shared with Admin, same as `assistant-connection`. The Assistant already knows the page through `describe_page` and `read_analysis`; the block id is enough for it to find the component |
| 3 | Exact starter texts | The Shell brief's short wording: text → Explain this passage, Rewrite it, Make it shorter, Cite the run; chart point → Explain this point, Why it changed, Rows behind it, Annotate | The artboard's "for the executive briefing" and "behind each number" belong to the sample document, not to any page |
| 4 | What does clicking "✦ N" do? | Opens All conversations grouped "On <block title> N" first and "Elsewhere" after, instead of reopening N tabs | One place to find Conversations; five tabs at once is noise. Pending row 128 updates the Shell brief |
| 5 | Copy of the empty Conversation opened from a selection | Title by kind: "Ask about the selected text" / "Ask about this point"; description "Answers stay here." only | The artboard's second sentence ("a rewrite comes back as a proposal in the block") is false since pending rows 13 and 114. Never ship copy that is no longer true (pending row 129) |
| 6 | Is the registry limited to predefined kinds? | No. Any kind a page registers is accepted; each registration declares the slots it admits (Ask always; Comment and Assign as flags) | "Magic cursor" puts any component into context; only some positions (blocks in a report) admit comments or tasks |

Given by the repo, not asked: the page to build on is the Analysis Document and Editor (no Report page exists yet); the bar sits under the selection as drawn; the composer chip reads "On [Selected text ×]" / "On [W13 · 19.9% ×]" (artboards win over the feature brief's "Selected text · Report"); ⌘I with no selection does nothing; the selected excerpt reaches the model and the stored turn but never a log (AGENTS.md rule 12); a selection that crosses two blocks, or sits in the dock, the code editor or a form field, shows no bar.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `apps/web/src/stores/` | New `selection` store; `assistant` store gains a selection per Conversation and the grouped All conversations state | `apps/web/README.md`, `apps/web/src/stores/assistant.ts`, `apps/web/src/stores/assistant.types.ts` |
| `apps/web/src/shell/` | Selection bar component, ⌘I in `shortcuts.ts`, composer chip with ×, empty-state starters by kind, All conversations grouping | `AssistantComposer.tsx`, `AssistantConversation.tsx`, `AllConversations.tsx`, `shortcuts.ts`, `shortcut-list.ts`, `platform.ts` |
| `apps/web/src/pages/analyses/` | Document and Editor register text and chart point selections; markers on `BlockList` rows and Document section heads | `AnalysisDocument.tsx`, `BlockDetail.tsx`, `BlockList.tsx`, `BlockOutputView.tsx`, `document.ts` |
| `apps/web/src/services/assistant/` | Contract copy gains `selection` on turns, summaries and the catalog query | `assistant.contract.ts`, `index.ts` |
| `services/assistant/src/conversation/` | `context.selection` validated and stored; summaries expose it; catalog gains the selection dimension; migration `0013` | `turn-context.request.ts`, `turn.ts`, `conversation.ts`, `get-catalog/`, `catalog-command.ts`, `infrastructure/postgres-*.ts`, `migrations/0010_analysis_starters.sql` |
| `packages/ui` | Consumed only: `SelectionAsk`, `SelectionToolbar`, `ConversationMarker`, `ContextChip`, `ContextChipRemove`, `AssistantStarters`, `Kbd`, `ChartFromSpec` (`onSelectionChange`, `onAsk`). No change expected | `packages/ui/src/components/selection-ask/selection-ask.tsx`, `packages/ui/src/components/chart/chart-from-spec.tsx` |
| `docs/decisions/0018-assistant-contract.md` | Amendment: `context.selection`, `selection` on summaries, `selection` on the catalog | the ADR |
| Design | `docs/design/modules/00-shell/brief.md` point 7, `docs/design/mockups/shell/Select-Text.dc.html`, `Select-Chart.dc.html`, `docs/design/modules/02-analysis/brief.md` "Selection per block type", `docs/design/mockups/design-system/components/SelectionAsk/README.md` | |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-selection-bar` | Selecting text in a commentary block shows "✦ Ask ⌘I"; clicking or ⌘I opens the Assistant on a new Conversation with the chip "On [Selected text ×]" | 4 |
| `02-selection-context-and-starters` | The selection travels with every turn, the service stores and exposes it, the catalog serves starters per selection kind and the empty Conversation shows them under "Ask about the selected text · Answers stay here." | 3 |
| `03-chart-point-selection` | Clicking a chart point marks it and offers Ask; the Conversation opens with "On [W13 · 19.9% ×]" and the chart point starters; ⌘I, Esc and click-away behave | 2 |
| `04-conversation-marker` | Blocks with Conversations show "✦ N" in the Editor list and the Document; clicking it opens All conversations grouped on that block | 2 |

## Design gaps recorded

Rows 128 to 131 of `docs/design/05-pending.md` (committed on `feat/assistant-selection-ask`): the marker opens the grouped list instead of tabs (Shell brief and Select-Chart to update); the empty-Conversation copy and short starters (Select-Text to update); the registry's slot flags per kind and the undrawn states (grouped All conversations, chart point ring on dark theme to check in the library's fidelity); Admin shows the selection kind of a catalog command.

## Open questions

None. The briefing does not end with open questions.
