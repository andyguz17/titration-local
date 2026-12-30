# The Library

Slug: `library-page` · Created: 2026-12-07 · Branch: `feat/library-page` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/library-page` · Slot: 7 · Issue: #382

## Request

`/analyze library-page`: build the feature brief `docs/modules/11-library/library-page/brief.md` (the Library: every saved analysis and report, and opening one again).

## Understanding

A person opens Library from the menu and sees every analysis the Organization saved, newest update first, each with its name, where it came from, its version, how fresh its data is, its owner and when it was updated. They filter and search by name, playbook or person. Picking a name shows that analysis on the right as it is now, with an invitation and the suggestions of the answer that last changed it on the left; the first thing they ask starts a new conversation about that analysis. The Assistant can list the Library too.

## Scope

In:
- The Library entry of the menu leads to the page: title, one sentence, New conversation.
- All and Analyses with counts; Reports drawn and disabled; a search by name, playbook or person; newest update first; the list loads 50 rows at a time while scrolling.
- One row per saved analysis: kind icon, name, second line (kind, origin, version), Data, Owner, Updated.
- Empty, no result, loading and error states.
- Opening a row: `/library/<analysis id>`, the analysis on the right, invitation and suggestions on the left, the menu as a rail; the first message starts a conversation about it.
- An Assistant tool that lists the Library.
- The Library artboards and brief brought in line with the decisions below.

Out:
- The block analyses of the earlier design, their folder page `/analyses` and the tools `titration_list_analyses` / `titration_get_analysis`: untouched; issue #486 retires them (it needs `report-artifact` #385 and `analysis-runs-and-schedule` #383 first).
- Reports as rows and the Status column: `report-artifact` (pending row 286).
- Renaming, deleting, a row's menu, folders or grouping (pending rows 213, 236).
- An order control (pending row 284).
- Writing suggestions with a model when the answer left none (pending row 287).
- Any release.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which analyses are rows, and what happens to the old folder page | Only page analyses saved with Save to Library. The old page is not touched here | Issue #486 already retires the earlier design and depends on features not built yet |
| 2 | Where the three suggestions on opening come from | They are the suggestions of the answer (turn) that made the newest version, already stored with that turn. Nothing is generated on opening and no model is called | Andy: they must be kept with the last state of the analysis and never regenerated on entering; reuse what is already computed |
| 3 | What shows when that answer left no suggestions | The invitation alone, no suggestions, no error | Simplest; pending row 287 |
| 4 | Status column while only analyses are rows | No Status column (canvas option Status A) | An analysis has no Draft or Published state |
| 5 | Empty, no result, loading, error | As drawn in the proposal canvas, same page in every state, copy below | Same pattern as the Conversations page; no separate Unavailable state because titration serves the list |
| 6 | Order control | None; always newest update first (canvas option Order A) | One order is all the scenarios need; pending row 284 |
| 7 | Reports filter | Drawn, disabled, no count, until reports are rows | A drawn control without its functionality is shown disabled |
| 8 | Data cell | "As of YYYY-MM-DD HH:MM": the oldest data date among the results of the newest version, the rule the artifact panel already uses; a dash when there is none | Existing rule; pending row 285 |
| 9 | Owner | The analysis's stored owner, as a person's name | Already stored; one person until people exist (pending row 234) |
| 10 | Search and loading | Search runs in the service over name, playbook name and owner name; cursor paging, 50 rows per stretch, more on scrolling near the end; counts follow the search | Same as the Conversations list; no visible cap |
| 11 | Opening | `/library/<analysis id>`; no conversation exists until the first message; then the conversation is created with the analysis as its context and the person lands in it with the analysis open. A change asked there is the next version of the same analysis | A conversation is only created on first send today; an analysis is one thing whoever talks about it |
| 12 | An analysis shown outside the conversation that made it | Allowed inside the Organization: the web no longer treats it as missing | Needed by 11; the service already checks only the Organization |
| 13 | The Assistant and the Library | A new tool lists the Library with the same search | What a person can do, the Assistant can do |
| 14 | Fold into the original canvas | Confirmed by Andy 2026-12-07: L1 redrawn (no Status, no order control, Reports disabled, four analysis rows, All 4 / Analyses 4); four new boards Empty, No result, Loading, Error; L2 unchanged, the brief notes where its suggestions come from; Decision log row; row 214 closed for the Library; rows 284-287 | refine-canvas |

Copy fixed by the proposal canvas (https://claude.ai/artifact/UyWRb541mmbMSeHGQB98KF, sources in `proposal/` of this folder):

- Head: "Library" · "Everything you and your team have saved: analyses and reports." · "New conversation".
- Filters: "All", "Analyses", "Reports" (disabled). Search placeholder "Search by name, playbook or person", label "Search the Library".
- Columns: Name, Data, Owner, Updated.
- Second line: "Analysis · from the playbook <name> · version <n>" or "Analysis · made by the Assistant, no playbook · version <n>".
- Empty: "Nothing saved yet" · "An analysis is listed here once you save it to the Library from its conversation."
- No result: "Nothing in the Library matches this search" · "Nothing saved has “<text>” in its name, its playbook or its owner." · button "Clear search".
- Error: "The Library could not be loaded" · "Something went wrong while reading the list." · button "Try again".
- Opening: heading "Ask about this analysis" · "Or say what to change. The page on the right updates as it is made."

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design` | Fold the decisions into the Library boards and brief | `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/modules/11-library/brief.md`, `docs/design/mockups/conversation-first/gen/` |
| `services/titration` | One list of what the Organization saved; the turn that made the newest version | `.agents/skills/backend/SKILL.md`, `services/titration/README.md`, `Titration.Application/Analyses/Pages/`, `Titration.Infrastructure/Analyses/Pages/NpgsqlPageAnalysisReader.cs`, `Titration.Api/Analyses/AnalysesEndpoints.cs`, ADR 0015, 0035 |
| `services/mcp` | The tool that lists the Library | `services/mcp/README.md`, `services/mcp/Titration/PageAnalysisVersionTools.cs` |
| `services/assistant` | Read the suggestions of a turn by its id | `services/assistant/README.md`, `migrations/0025_turn_suggestions.sql`, `src/conversation/infrastructure/postgres-conversation-store.ts` |
| `packages/ui` | Name cell with kind icon and second line | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `packages/ui/src/components/table` |
| `apps/web` | The page, its states, opening an analysis | `apps/web/README.md`, `apps/web/src/pages/conversations/`, `apps/web/src/shell/entries.ts`, `router.tsx`, `useOpenAnalysis.ts`, `useArtifactOpen.ts`, `useStartConversation.ts`, `apps/web/src/stores/page-analysis.ts`, `apps/web/src/pages/conversation/AnalysisPanel.tsx`, ADR 0013, 0033 |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design-fold` | The Library boards and brief say what was decided | 1 |
| `02-library-list` | The service lists what the Organization saved, with search, and the Assistant can list it | 3 |
| `03-library-page` | The Library page with filters, search and states | 3 |
| `04-open-from-library` | Opening a row shows the analysis with an invitation and suggestions; asking starts a conversation about it | 3 |

## Design gaps recorded

Rows 284 (order), 285 (Data cell with no result), 286 (Status column when reports are rows), 287 (no suggestions when the answer left none) in `docs/design/05-pending.md`, commit `1444ecf8` on `feat/library-page`.

Owed by the analyst after `/execute`: publish the full artboard set to the original canvas (`docs/design/03-artifacts.md`, "Titration · conversation first") and delete the proposal canvas; propose a comment on issue #486 naming the folder list page (`AnalysesLanding`, `FolderList`, `ListAnalysesInFolder`).

## Open questions

None. The briefing does not end with open questions.
