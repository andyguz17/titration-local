# The conversation as a page

Slug: `conversation-page` · Created: 2026-11-23 · Branch: `feat/conversation-page` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/conversation-page` · Slot: 3

## Request

`docs/modules/01-conversation/conversation-page/brief.md` (feature brief written by `/extract-features`). It is the first "Read first" item of every ticket.

## Understanding

A person opens Titration on a conversation, not on a list. Start greets them and offers a composer and four ways to start; asking opens a conversation page where every answer reads the same way: the question, "Worked for N s", one or two sentences, and up to three suggestions of what to ask next. Everything the Assistant can do today (Plans, questions, confirmations, slash commands, Stop) keeps working inside that page. The Assistant dock, its tabs, the Ask bar, the command palette and the Home page are removed.

The mockups are a guide, not the whole product: functionality that exists today and has no artboard in the conversation-first canvas is kept with its existing components and recorded as a pending row for the redraw. It is never dropped because it is not drawn.

## Scope

In:
- Start at `/`: the orb (breathing, still under reduced motion), the greeting by time of day and first name, the composer with the data date, four starters, "No playbooks yet" with its link
- The conversation page at `/conversations/:id`: the thread in a centred column, the composer docked at the foot, the conversation's title in the top bar
- New conversation in the menu (and Ctrl N) leads to `/`; a Recent row opens its conversation and is marked while it is open
- The shape of an answer: question; "Worked for N s", which opens the trace of steps; the answer text; the data line under it; up to three suggestions under the last answer, each one sent when picked
- While the Assistant works: what is done so far, one live line, Stop in the composer
- A message sent while the Assistant works waits in the thread, in order, with "Send now" and a way to remove it
- The Plan (card, Approve plan, running steps, Stopped and Continue), questions from the Assistant, confirmations and the slash menu, as they work today
- Links in an answer open inside the product
- The Assistant's contract: the conversation as a page kind, the four starters as catalog commands, suggestions in a turn, how to write links, and no rule forcing a question with options when the data cannot answer
- Removal of the dock, tabs, conversation list of the dock, selection ask, conversation markers, the command palette with the Ask bar, their shortcuts, the Home page, and the Assistant controls of the earlier-design pages

Out:
- The artifact, its row in the conversation, the split with the artifact on the right, blocks: `analysis-artifact` (module 02)
- Attach: drawn disabled; `conversation-documents` enables it
- The playbooks button of the composer: drawn disabled reading "No playbooks"; `conversation-playbook-questions` enables it
- "Where does this come from?" on a number: `conversation-number-source`
- The list of conversations and See all (stays disabled): `conversations-page`
- Any work on the pages of the earlier design beyond removing their Assistant controls: they stay reachable by address and are deleted when the Analysis module is complete (pending row 245)
- How the Assistant words an answer per case: the owner does not script behaviour; the feature fixes tools, context and the shape of the answer
- Speed (pending row 225), people and permissions (row 234), a release

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | The Assistant buttons on the earlier-design pages (Analyses, Reports, Tasks) have nowhere to open once the dock is gone | The pages stay unlinked, reachable by address only, until the Analysis module is complete, then they are deleted. Their Assistant controls leave with the dock; nothing is redirected | No effort on pages about to be replaced |
| 2 | Plans, confirmations and questions from the Assistant are not drawn in the new canvas | Kept as today in the conversation column: the Plan card with Approve plan, the steps under way with their loading and details, questions with options, confirmations. Blocks and the artifact on the right belong to `analysis-artifact` | The Plan idea stays; the mockup is a guide (row 239) |
| 3 | What a starter does when picked | It is a preprompt: it sends its own sentence and opens the conversation, with instructions for the Assistant behind it. Commands exist beside starters | Serves someone who does not know what to ask (row 243) |
| 4 | The slash menu is not drawn in the new composer | It stays: typing `/` in the composer of Start or of a conversation lists the commands | Existing functionality is kept (row 240) |
| 5 | Sending a message while the Assistant works | It is queued, visible in the thread as waiting, and carries "Send now", which stops the work under way and sends it at once | Stop already changes course; the queue covers "add a detail" (row 241) |

Settled by logic, shown to the owner and accepted with the structure:

| Topic | What is built |
|---|---|
| "Worked for N s" | Opens the existing trace of steps. N is the time from the turn's start to its end; the line carries no count of steps and never reads "Thought for" (row 244) |
| Stopped or failed mid-answer | The existing status: "Stopped" for a stopped answer, Retry on a failed or not-sent one, "Stopped after step N of M" on a Plan (row 244) |
| A conversation being opened; the Assistant not reachable | The existing loading line and "The Assistant is not connected yet. Your question is kept in this conversation." (row 244) |
| The line under an answer | The existing sources line: "From your data · as of <data date> · How this was counted"; the last part opens the same trace |
| Suggestions | The Assistant proposes them when it closes its answer, at most three, shown under the last answer only; picking one sends it as a message |
| Cannot answer | The prompt no longer forces a question with options and "Stop here"; the Assistant answers in text and links what it names. What it says is its judgement |
| The queue | Several messages wait in order; each can be removed before it leaves; the queue lives in the browser (no service change) and does not survive a reload |
| Routes | `/` is Start; `/conversations/:id` is a conversation; New conversation leads to `/`; the conversation is created by the first message |
| Context | The conversation is its own page kind (`conversation`) in ADR 0018; the commands and the page guide that were Home's move to it; the Shell's client tools (`navigate`, `describe_page`) stay |
| Leaving a conversation that is working | The work goes on; opening it again from Recent shows it |
| Home | The page is deleted with Needs you, Pick up, Coming up and Start here. `GET /home/sources` (the data date) and `GET /home/attention` (used by the Assistant through MCP) stay; `GET /home/recent` and `GET /home/upcoming` are removed |
| Keyboard shortcuts | Mod+K, Mod+J, Mod+I, the `g` keys, `?` and "Keyboard shortcuts" in the person's menu are removed with the palette (row 242). Ctrl N and Ctrl B remain |
| The orb | Breathes on Start and in the live line; `docs/design/01-design-system.md` no longer says the glyph never animates |

Starter sentences (title · subtitle → what is sent):

| Title | Subtitle | Sent |
|---|---|---|
| Analyse something | Get the numbers behind a question | I want to analyse something |
| Write a report | Turn results into a document to share | I want to write a report |
| Follow up on a finding | Give someone a task and track it | I want to follow up on a finding |
| See our data | What we receive and how fresh it is | What data do we receive and how fresh is it? |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | New parts: orb, Start composer and starter tiles, suggestions, in-product link in `RichText`, thread status line, waiting message. Later the dock parts are removed | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` ("Assistant parts"), `docs/decisions/0012-helios-ui-component-library.md`, `packages/ui/src/components/assistant-panel/`, `composer/`, `rich-text/`, `slash-menu/starters.tsx`, `sidebar/brand.tsx`, `split/` |
| `services/assistant` | Page kind `conversation`, starters with title and subtitle, suggestions in a turn, prompt | `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`, `docs/decisions/0018-assistant-contract.md`, `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`, `services/assistant/src/conversation/turn-context.request.ts`, `catalog-command.ts`, `get-catalog/`, `tools/`, `assistant-event.ts`, `send-turn/turn-recorder.ts`, `services/assistant/src/conversation/infrastructure/system-prompt.ts`, `services/assistant/.agent/agents/assistant.md`, `.agent/skills/pages/page-home/SKILL.md`, `services/assistant/migrations/` |
| `apps/web` | Routes, Start, the conversation page, the store without tabs, the queue; removal of the dock, palette, Home and the Assistant controls of earlier pages | `.agents/skills/ui/SKILL.md`, `apps/web/README.md`, `docs/decisions/0013-web-app-architecture.md`, `apps/web/src/shell/` (`router.tsx`, `entries.ts`, `pageKind.ts`, `Shell.tsx`, `AssistantDock.tsx`, `AssistantConversation.tsx`, `AssistantComposer.tsx`, `Palette.tsx`, `shortcuts.ts`, `RecentConversations.tsx`, `AppSidebar.tsx`, `AppTopbar.tsx`, `currentPage.ts`), `apps/web/src/stores/assistant*.ts`, `apps/web/src/services/assistant/`, `apps/web/src/pages/home/` |
| `services/titration` | Remove `GET /home/recent` and `GET /home/upcoming` with their use cases and tests; regenerate the OpenAPI document | `.agents/skills/backend/SKILL.md`, `services/titration/Titration.Api/Home/HomeEndpoints.cs`, `services/titration/Titration.Application/Home/`, `services/titration/Titration.Tests/Home/`, `docs/decisions/0015-*.md` |
| `docs/` | ADR 0018 and 0013 amendments, `ROADMAP.md`, `docs/design/01-design-system.md`, READMEs, the `ui` skill's component table | `AGENTS.md` rules 3, 4, 13, `.agents/skills/commit-and-pr/SKILL.md` |

Design sources for every UI ticket: `docs/design/modules/01-conversation/brief.md` and the artboards in `docs/design/mockups/conversation-first/project/`: `Main-Empty.dc.html`, `Main.dc.html`, `Quick-Fact.dc.html`, `Cannot-Answer.dc.html`, `Artifact-Making.dc.html` (its left column only).

## Names the tickets fix

Epic 01 names the new parts; later tickets use them: `Orb`, `StartComposer`, `StarterTiles` with `StarterTile`, `Suggestions`, `ThreadStatus`, `QueuedMessage`, and the `onNavigate` prop of `RichText`. The Assistant's tool is `suggest_next`, its stream event `suggestions`, the turn field `suggestions: string[]`. Identity headers in validations: `X-Organization-Id: northgate-health`, `X-User-Id: andy`, `X-User-Role: editor`.

Also settled while the tickets were written: a starter tile shows its icon and title only, with the subtitle as accessible description (the artboard's stylesheet hides it); the data date keeps the product's existing wording (`formatDataAsOf`), not the artboard's `2026-10-06 04:12`; the not-connected line drops "⌘K still searches"; an address with an unknown conversation id reads "This conversation does not exist." (row 246); the chart's own Ask (`SelectionAsk` inside the chart part) stays in the library with no caller.

## Notes for `/execute`

- Before the validation phase, build the library from the finished branch (`pnpm --filter @helios/ui build`) and only then start the stack: the web serves `packages/ui/dist`, and the offline validations of `05-retire-dock-ask-palette-home/04-remove-dock-parts-from-ui` read that built output. No validator rebuilds it.
- The six validations of epic 01 each run the whole `@helios/ui` test suite; run them a few at a time if the box is loaded (issue #189, flaky tests).
- `05-retire-dock-ask-palette-home/05-roadmap-and-design-system` leaves the literal `#NN` in `ROADMAP.md` for the committer to replace with the pull request number.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-ui-parts` | The new parts exist in `@helios/ui` and can be seen in Storybook, light and dark | 6 |
| `02-assistant-in-a-conversation` | The Assistant service accepts the conversation as a place, serves the four starters and returns suggestions with a turn | 4 |
| `03-start-and-conversation-page` | Titration opens on Start; asking opens a conversation page where the answer, the Plan, questions and the slash menu work | 5 |
| `04-the-whole-answer` | Suggestions that are sent when picked, links that open inside the product, and the queue with "Send now" | 3 |
| `05-retire-dock-ask-palette-home` | No dock, no Ask bar, no palette and no Home anywhere; the earlier pages open by address without Assistant controls | 5 |

## Design gaps recorded

Rows 239 to 246 of `docs/design/05-pending.md`, committed on `feat/conversation-page`: the Plan, questions and confirmations (239); the slash menu (240); the waiting message with "Send now" (241); the keyboard shortcuts list (242); what the starters send (243); the states of rows 214, 217 and 218 built with existing parts (244); the earlier-design pages to remove after Analysis (245); the copy for a conversation that does not exist (246).

## Open questions

None. The briefing does not end with open questions.
