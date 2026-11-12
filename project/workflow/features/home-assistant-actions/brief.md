# Home assistant actions

Slug: `home-assistant-actions` · Created: 2026-11-12 · Branch: `feat/home-assistant-actions` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/home-assistant-actions` · Slot: 4

## Request

`docs/modules/01-home/home-assistant-actions/brief.md` (feature brief written by `/extract-features` on 2026-10-20). It is the first "Read first" item of every ticket, read together with the decisions below, which replace what went stale in it.

## Understanding

The Assistant works on Home the way the page does. Ask in the page head opens the Conversation with "Home" as the context; the Ask icon on a row opens it with that row as the context, so the first question needs no retyping. The Assistant can list what needs attention and say how fresh the data is from the same service the page reads, and both answers carry the "data as of" line. Re-running a failed scheduled run goes through a Plan the person approves in the Conversation. Home commands appear in the slash menu grouped by policy.

## Scope

In:
- Two Assistant tools over the Home answers of `services/titration`: list attention, describe sources (naming the sources that are late).
- The head Ask and the row Ask on the real Home page, with the context token; a Home row as a new kind of context with three starters that are the same for every row.
- Home falls to a single column when the Assistant panel leaves no room for the margin.
- Home commands in the catalog: `attention`, `fresh`, `re-run`, `open` (plus the existing `explain`), each with its policy.
- The Assistant's guide for the Home page (which tools it has there; a re-run goes through a Plan).
- The note under the starters title no longer promises proposals in the page.

Out:
- An "open an item" tool: the Shell's `navigate` client tool already does it (ADR 0020).
- A new re-run tool: `titration_re_run` exists; the Plan is the proposal (ADR 0020, pending row 114). No proposal rendered in Analysis.
- Dismissing an item (no tool in phase 1).
- Filtering by role or by person: there is no identity yet; the general user sees everything of the Organization, as in Tasks. `home-role-routing` owns the filter.
- The amber data line and the "Source late" row on the page (pending row 82, `home-page`).
- Editing the catalog per role (Admin). Linking each tool to a policy: policies stay on catalog commands.
- A "last cleared" time for the empty answer: no such data exists.
- Any fixed choreography of the Assistant (when to navigate, what to say): its judgement.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | ADR 0014 holds Organization-scoped tools until identity propagates. Wait? | Build now with the general user, exactly as Tasks: no role or person filter; entities are related when identity exists. ADR 0014 gets a dated note. | Andy, 2026-11-12: anything that depends on identity waits, but this does not; "what needs my attention" checks everything because there are no roles yet. |
| 2 | After a re-run is approved, does the person stay on Home or go to Analysis? | Not fixed. The Assistant has `navigate` and `titration_get_run` and decides. The only fixed part: the re-run goes through a Plan (ADR 0020). | Andy: "no podemos hardcodear cada escenario posible"; staying or navigating is the Assistant's critical thinking. |
| 3 | May the Assistant name a late source the page does not flag? | Yes. The tool returns what the service knows; the database is the source of truth. The page is unchanged here. | Andy: whatever MCP reaches, the Assistant may answer; a page that disagrees is missing a reload. |
| 4 | Starters when the Conversation opens from a row | One set for every row: "What is this?", "Why does it need me?", "What can I do about it?" (proposal canvas, option A). | Recommended and accepted: no script per row kind; later kinds need no change. |
| 5 | Head Ask, slash menu and note copy | As drawn in the proposal canvas (P1, P3): token "Home"; starters "What needs me?", "Is the data fresh?", "Explain what this page shows"; commands `/attention`, `/fresh`, `/explain` under Answers here, `/re-run` under Proposes in the page, `/open` under Does now; note "Answers stay here. Changes wait for your approval in this Conversation." | Accepted with the structure, 2026-11-12. |
| 6 | Home beside the open panel | The margin stacks under Needs you when the layout is too narrow (drawn in the proposal canvas). | The real page squeezes Needs you to about 289 px at 1440 with the panel open. |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | `GET /home/sources` names late sources | `.agents/skills/backend/SKILL.md`, `services/titration/Titration.Application/Home/`, `Titration.Infrastructure/Hie/HieSourcesReader.cs`, `Titration.Tests/Home/` |
| `services/mcp` | two tools | `services/mcp/README.md`, `services/mcp/Titration/RunTools.cs`, `services/mcp/Results/ToolResult.cs`, `Titration.Mcp.Tests/` |
| `services/assistant` | row context kind, catalog migrations, page guide | `services/assistant/README.md`, `src/conversation/catalog-command.ts`, `src/conversation/turn-context.request.ts`, `src/conversation/infrastructure/system-prompt.ts`, `migrations/0013_selection_starters.sql`, `.agent/skills/pages/page-home/SKILL.md` |
| `apps/web` | Ask buttons, starters title, note | `.agents/skills/ui/SKILL.md`, `apps/web/src/pages/home/`, `apps/web/src/stores/assistant.ts`, `apps/web/src/shell/AssistantConversation.tsx`, `apps/web/src/pages/analyses/AnalysisHead.tsx` |
| `packages/ui` | `MarginLayout` stacking, fixtures copy | `packages/ui/src/components/section/section.tsx`, `packages/ui/src/components/attention-row/attention-row.tsx`, `packages/ui/src/components/page-head/page-head.tsx` |
| `docs/` | Home canvas and brief fold-in, ADR 0014 note, feature status (analyst, first commit of the branch) | `docs/design/modules/01-home/brief.md`, `docs/decisions/0014-titration-service.md`, `docs/decisions/0018-*`, `docs/decisions/0020-*` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-home-tools` | The Assistant answers what needs attention and how fresh the data is, with the data as of line | 3 |
| `02-ask-from-home` | Ask in the head and on a row open the Conversation with the right context; Home stays readable beside the panel | 4 |
| `03-home-commands-and-re-run` | The slash menu on Home lists the Home commands by policy; a re-run goes through a Plan | 2 |

## Design gaps recorded

Decided in the briefing through a proposal canvas ("Home · proposal 2026-11-12") and folded into the Home canvas and `docs/design/modules/01-home/brief.md` by the analyst on the branch: the "Home" token, the row token, the row starters, the slash menu on Home, Home in one column beside the panel. No row deferred to `docs/design/05-pending.md`.

## Open questions

None. The briefing does not end with open questions.
