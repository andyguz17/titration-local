# Assistant connection

Slug: `assistant-connection` · Created: 2026-10-20 · Branch: `feat/assistant-connection` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-connection`

## Request

`/analyze docs/modules/00-shell/assistant-connection/brief.md`, the feature brief (Shell, roadmap SH-4 and SH-10, phase 1.1, depends on `assistant-panel`).

## Understanding

The Assistant starts answering. A question typed in the dock reaches `services/assistant`, the person sees what the Assistant is doing while it works (connecting, thinking with its last thought, using a tool), the answer streams in, and Stop interrupts it. Each answered turn keeps "Thought for N s", which opens to show the reasoning and the steps with their time. When an answer used data, its sources line says so; when it did not, nothing is shown. Conversations are stored by the service, so they follow the person to another device. Typing `/` opens the slash menu: the support for commands, grouped by policy and filtered by page and role, with `explain` as the first real command and two sample commands that exist only in development so the other two groups can be verified. When the service cannot be reached the panel says so, the question stays as "Not sent", and a bar under the topbar says it is reconnecting until it succeeds.

## Scope

In:
- ADR 0015, the contract between `apps/web` and `services/assistant`: create, list and get conversations; send a turn as a stream; stop a turn; the command catalog; headers; error shape; events.
- `services/assistant`: conversations with title and origin, turns stored with status, thinking, steps and sources; `thinking`, step and `sources` events; Stop; correlation ids and one structured line per turn; the `commands` table and `GET /catalog`; running a command under its policy; the development-only sample commands.
- `apps/web`: streaming in the HTTP client, the assistant service functions, the store wired to the service, the working line, Stop, "Thought for N s", Stopped, Failed with Retry, the sources line, Unavailable with the reconnecting bar, history from the service, the slash menu, starters, policy rendering.
- `packages/ui`: the parts the artboards need and the library lacks (working line, thought, turn status, Stop in the composer, the notice bar), with a story each.
- Aspire: the development flag for the sample commands; READMEs kept true.

Out:
- Tools, MCP, skills behind real commands: `services/assistant` work under ADR 0010 and each module's features. `open`, `search` and `list attention` register when what they need exists (Home for attention, phase 2 for search).
- Proposals and plans rendered as page changes: Analysis. Here a proposal is only shown in the conversation.
- Admin editing of the catalog; authentication; roles beyond the session header.
- Retention, deleting or renaming conversations.
- Model choice and prompt design beyond enabling the model's reasoning stream.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Which commands ship now? | Support for slash commands with one real command, `explain` (Answers here). Two sample commands, `/propose-sample` (Proposes in the page) and `/do-sample` (Does now), exist only when the service runs with `ASSISTANT_SAMPLE_COMMANDS=true`, which Aspire sets in development; both are editor-only so the role filter is verifiable. `open`, `search` and `list attention` wait for what they need | Only `explain` works with today's connections; the menu's grouping, role filter and execution must still be verifiable |
| 2 | Where does the catalog live? | A `commands` table in the Assistant's PostgreSQL: rows with `organization_id` `*` are product defaults (`explain` and the two samples, the samples flagged), rows with an Organization id are that hospital's additions, which Admin › Assistant capabilities will edit later. `GET /catalog` returns both sets for the caller's Organization, filtered by page kind, role and the sample flag | One source, two consumers; nothing demo-specific in a migration except the product defaults |
| 3 | When is the sources line shown? | Only when the service sends a `sources` event with verified values from a tool that used data; absent otherwise. Never filled in, never defaulted. Scenario S1 of the feature brief changes accordingly: a plain answer ends without a sources line | Andy: "nunca inventamos nada si no existe; datos mostrados siempre verificados" |
| 4 | Feedback while the Assistant works? | In this feature, drawn first (Shell canvas v14, artboards S4f–S4k): a working line under the question ("Connecting…", "Thinking…" with the last thought in italics on one line, "Consulting <tool>…"), Send becomes Stop; when the answer arrives the line folds into "Thought for N s" above it, which opens in place to the reasoning and the steps with their time, kept with the turn | Andy: feedback to the person matters and the feature is wanted; drawn with Claude Design before building, as rule 10 asks |
| 5 | One word or the last thought? | The last thought (option 2b) | Andy chose it on the proposal canvas |
| — | Given by the repo and stated here | Transport: the service already streams SSE (`POST /conversations/{id}/messages`); the ADR writes it down as `/turns` with the new events. Organization: `X-Organization-Id` from the session configuration, which gains an `id`. Role: `X-User-Role` (`viewer` or `editor`) from the session configuration until Admin brings identity (ADR 0014). Titles: pending row 72. Unavailable copy: row 71 as closed on 2026-10-20. Bar copy: "Reconnecting to the Assistant…". Local history: the browser copy from `assistant-panel` is discarded; browser storage keeps only the dock state and a cache of the server list. Thinking: the service streams what the model emits when asked to reason; if nothing is emitted the line says only "Thinking…". Failed turns: the service's error codes map to one plain sentence; no code, no model name. Retention and deletion: out. Validation ports 5184 and 3010 (OviGen holds 5174 and 3000); a throwaway PostgreSQL in Docker on 5485 | AGENTS.md rules 9, 10, 12; ADR 0010, 0011, 0013, 0014; pending rows 42, 71, 72 |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/decisions/` | ADR 0015, the Assistant contract | `docs/decisions/README.md`, `docs/decisions/0010-strands-harness-for-the-assistant.md`, `docs/decisions/0011-postgresql-for-service-persistence.md`, `docs/decisions/0013-web-app-architecture.md`, `docs/decisions/0014-titration-service.md` |
| `services/assistant` | Turns, Stop, events, catalog, logs, correlation ids | `services/assistant/README.md`, `.agents/skills/backend/SKILL.md`, `services/assistant/src/conversation/`, `services/assistant/migrations/`, `services/assistant/src/conversation/tools/README.md` |
| `apps/web` | Streaming client, assistant service functions, store, dock states, slash menu | `apps/web/README.md`, `.agents/skills/ui/SKILL.md`, `apps/web/src/services/http/client.ts`, `apps/web/src/services/assistant/index.ts`, `apps/web/src/stores/assistant.ts`, `apps/web/src/shell/AssistantDock.tsx`, `AssistantConversation.tsx`, `AssistantAnswerView.tsx`, `AssistantComposer.tsx`, `AppTopbar.tsx`, `apps/web/src/app.config.ts`, `apps/web/vite.config.ts` |
| `packages/ui` | Working line, thought, turn status, Stop, notice bar, slash menu wiring | `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/src/components/assistant-panel/`, `packages/ui/src/components/composer/composer.tsx`, `packages/ui/src/components/slash-menu/slash-menu.tsx`, `packages/ui/src/components/proposal/proposal.tsx`, `packages/ui/src/components/spinner/spinner.tsx`, `packages/ui/src/components/source-line/source-line.tsx` |
| `apphost/` | `ASSISTANT_SAMPLE_COMMANDS` for the assistant resource | `apphost/README.md`, `apphost/apphost.cs`, `.agents/skills/aspire-apphost/SKILL.md` |
| `docs/design/` | Shell canvas v14, brief, pending rows (committed on the branch by `/analyze`) | `docs/design/modules/00-shell/brief.md` (States, Decision log), artboards `Assistant-Connecting`, `Assistant-Thinking`, `Assistant-Tool`, `Assistant-Answered`, `Assistant-Stopped-Failed`, `Assistant-Unavailable` in `docs/design/mockups/shell/` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-contract-and-service` | The service offers everything the dock needs, verifiable with curl: contract ADR, correlation ids and turn logs, conversations created and listed, turns stored with status, thinking, steps and sources, the new events, Stop | 6 |
| `02-web-connection` | The dock talks to the service: streaming client, service functions and store, working line and Stop, thought and failed turns, sources line, Unavailable with the bar | 6 |
| `03-history-from-the-service` | All conversations comes from the service and a stored conversation reads the same on another device | 1 |
| `04-commands` | The slash menu end to end: catalog in PostgreSQL and `GET /catalog`, running a command under its policy, the menu in the composer, starters and policy rendering, the Aspire flag | 5 |

## Design gaps recorded

Rows 76 (slash menu empty and unavailable copy), 77 (the "Does now" receipt), 78 (`Assistant-Slash` lists commands no module registered) in `docs/design/05-pending.md`. Rows 42 (Shell part) and 71 closed. Shell canvas v14 and brief Decision log carry the working states.

## Open questions

None. The briefing does not end with open questions.
