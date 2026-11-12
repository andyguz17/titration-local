# Ticket 03 · Web: client-tool registry, resume, confirmation card and action lines

Feature: `analysis-assistant` · Epic: `03-client-tools-and-confirmations` · Size: M · Depends on: `03-client-tools-and-confirmations/02-confirmation-as-a-pause`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 3, 5, 7 and the risk notes: the page re-reads after writes, nothing hidden)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 13)
- `.agents/skills/ui/SKILL.md` (no modals; proposals live in the Conversation; the component map)
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" point 8 (the dashed accent border, Reject and Accept) and `docs/design/mockups/analysis/Workbook-Proposal.dc.html` (the card's look; the one-plan card reuses it)
- `docs/decisions/0018-assistant-contract.md`
- `apps/web/src/services/assistant/index.ts`, `assistant.contract.ts`, `src/services/http/sse.ts`, `src/stores/assistant.ts`, `assistant.turns.ts`, `assistant.types.ts`, `src/shell/AssistantConversation.tsx`, `AssistantAnswerView.tsx`, `AssistantWorking.tsx`, `AssistantTurnStatus.tsx`, `AssistantComposer.tsx`
- `packages/ui/src/index.ts` (`Proposal`, `ProposalHeader`, `ProposalActions`, `WorkingLine`), `packages/ui/src/proposal/proposal.tsx`
- `apps/web/src/stores/analyses.ts` (what to re-read: the open analysis, the folder lists)
- `services/assistant/README.md` ("Send a turn", as updated by tickets 01 and 02)

## Requirement

The web side of pause and resume, and the lines that make every action visible.

Registry: `apps/web/src/shell/clientTools.ts` exports `registerClientTool({ name, description, inputSchema, readOnly?, run })`, returning an unregister function, and `declaredClientTools()` for the turn request. A page registers in an effect and unregisters on unmount. Every turn and every resume sends the current declaration in `context.clientTools`.

Pause handling: on `tool.client`, the store runs the registered tool and posts `resume` with its result, or with `error` "The page cannot do that here" when no tool of that name is registered; the stream of the resume is consumed like the turn's. While running, the working line reads `Working in the page…`. On `confirm`, the Conversation shows a card: `Proposal` with the dashed border, the plan sentence, `ProposalActions` with Reject and Accept; the composer placeholder reads `Waiting for your answer`; pressing a button posts the resume with the decision; typing an answer sends a normal turn (the service treats yes and no). After the decision the card stays with the label `Accepted` or `Rejected` and no buttons; a turn ended `abandoned` shows the card with `Not answered`.

Reload while waiting: when a conversation loads with a `waiting` turn, the card is shown for a confirmation; for a client tool the registered tool runs and resumes, or resumes with `error` "The page is no longer open" when it is not registered.

Action lines: every step with a `line` renders as one line under the working area, in order, with the `link` as an inline link (`Open`) when present; `tool.failed` renders the error sentence in the same place. Steps from a subagent prefix the agent name (`Block author · Wrote block 2`).

Re-read after writes: when a `tool.finished` arrives for a tool with `readOnly: false` and `source: "mcp"`, the analyses store re-reads the open analysis (if the current page shows one) and the library lists it holds; the page updates without a reload.

Tests cover the registry, the pause and resume flow with a fake stream, the card's three states, the action lines and the re-read.

## Acceptance

1. Given a page that registered `echo_page`, when a turn makes the model call it, then the working line reads `Working in the page…`, the resume is posted with the tool's result, and the answer arrives in the same Conversation.
2. Given a `confirm` event, when the card shows, then it has the plan sentence and buttons Reject and Accept inside a dashed-border box; Accept resumes with `accept`, the card then reads `Accepted` with no buttons.
3. Given the card on screen, when the person types `no` and presses Enter, then the card reads `Rejected` and the Assistant's answer follows in the same turn.
4. Given a turn with steps carrying `line` "Created Weekly pending rate in Discharge" and a `link`, when it renders, then the line shows with an `Open` link to the link's path.
5. Given a `tool.finished` of a write MCP tool while the Editor of that analysis is open, when it arrives, then the analysis store re-reads it (the mocked service is called again) and the block list updates.
6. Given a conversation reloaded with a waiting confirmation, when it opens, then the card with Reject and Accept is there and works.
7. Given a client tool call for a name the page has not registered, when it arrives, then the resume carries `error` "The page cannot do that here" and the Assistant's answer says so.

## Constraints

- No modal, no popover: the card and the lines live in the Conversation.
- Vocabulary: Accept, Reject, Conversation; never chat, never "proposal" as a label (the component name stays).
- `packages/ui` is touched only if `Proposal*` cannot draw the card's `Accepted`, `Rejected` and `Not answered` states; say so in the report.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The Shell tools (ticket 04); Analysis tools (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green (and `pnpm --filter @helios/ui check` and `test` if touched).
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
