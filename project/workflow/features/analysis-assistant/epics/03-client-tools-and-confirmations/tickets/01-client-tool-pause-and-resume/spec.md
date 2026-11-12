# Ticket 01 · Client tools: pause and resume

Feature: `analysis-assistant` · Epic: `03-client-tools-and-confirmations` · Size: L · Depends on: `01-agent-knowledge/01-page-context-every-turn`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decision 3)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0010-strands-harness-for-the-assistant.md`, `0018-assistant-contract.md` (the turn, its ordered events, `done`, `error`, Stop)
- `services/assistant/src/conversation/assistant-harness.ts` (`AssistantTurn`, `resumeFrom`, the state saved when a turn ends), `infrastructure/strands-assistant-harness.ts`, `turn-session-storage.ts`, `strands-event-mapper.ts`, `turn-observer.ts`, `send-turn/`, `stop-turn/`, `get-conversation/`, `conversation-store.ts`, `infrastructure/postgres-conversation-store.ts`, `migrations/`
- The tool registry of epic 01 ticket 03 (`source: "client"`)
- `services/assistant/README.md`, "Send a turn"

## Requirement

A client tool is a tool the browser runs. The service exposes it to the model, pauses the turn when the model calls it, and resumes when the page answers.

Declaration: the turn request's `context` gains `clientTools: [{ name, description, inputSchema }]` (JSON Schema objects). They enter the turn's registry with `source: "client"` and `readOnly` from an optional `readOnly` field (default false), as fixed tools of every agent of the turn (the orchestrator and subagents alike). Names must match `^[a-z][a-z0-9_]*$` and not collide with a local or MCP tool; a collision is a 400.

Pause: when the model calls a client tool, the service emits `tool.started` as usual, then `tool.client` `{ callId, name, input, agent? }`, then `paused` `{ callId, reason: "client-tool" }`, and the stream ends. The turn's status becomes `waiting` and its `waitingFor` is `{ callId, kind: "client-tool", name, input }`; the harness state is saved so the turn can continue. `GET /conversations/:id` shows it.

Resume: `POST /conversations/:id/turns/:turnId/resume` with `{ callId, result?: <json>, error?: string, context }` (the same `context` shape as a turn, with the page's current `clientTools`, so a page reached by navigation adds its tools mid-turn). The response is the SSE stream of the rest of the turn, same event vocabulary, ending with `done`, `paused` again (another client tool) or `error`. `tool.finished` or `tool.failed` for the call is the first event. Unknown `callId`, a turn not `waiting`, or a mismatched `callId` answer 409 with the contract's error shape; a resume sent twice for the same call answers 409 the second time.

Abandon: a new `POST /turns` on a conversation whose latest turn is `waiting` first closes that turn: status `abandoned`, the stored answer text "The page did not answer", `tool.failed` recorded for the call; then the new turn runs. Stop on a waiting turn closes it as `stopped`.

Events in storage: the turn's `steps` record client tool calls like any tool with `source: "client"`; a `paused` marker with its time is kept so the history shows the wait.

Logging: `assistant.turn` lines gain `status` values `waiting`, `abandoned`; a line per pause and per resume with `callId`.

## Acceptance

1. Given a turn whose `context.clientTools` declares `echo_page` (input `{ text: string }`) and whose text is "Call the client tool echo_page with the text hello and repeat what it returns.", when the stream is read, then it ends with `event: paused` after a `tool.client` whose `name` is `echo_page` and `input.text` is `hello`; `GET /conversations/:id` shows the turn `waiting` with `waitingFor.callId`.
2. Given that call, when `resume` is posted with `{ callId, result: { echoed: "hello from the page" }, context }`, then the response stream starts with `tool.finished` for `echo_page` and ends with `done` and `"status":"answered"`, and the answer contains "hello from the page".
3. Given a resume with a wrong `callId`, when it is posted, then 409.
4. Given a waiting turn, when a new turn is posted, then `GET` shows the old turn `abandoned` with the text "The page did not answer" and the new turn `answered`.
5. Given a resume whose `context.clientTools` adds a second tool `second_tool`, when the model is asked (in the resumed turn) to call `second_tool`, then it can: the stream pauses again with `tool.client` named `second_tool`.
6. Given a turn declaring a client tool named `search_tools`, when it is posted, then 400 naming the collision.
7. Given a waiting turn, when Stop is posted, then the turn is `stopped` and a later resume answers 409.

## Constraints

- No server-side timeout: a waiting turn waits until resume, abandon or stop.
- The contract text of the README is updated now; ADR 0018 is amended by ticket 05.
- Input and result JSON of client tools are stored with the step but never logged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Confirmation (ticket 02); the web side (ticket 03); real client tools (ticket 04 and epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (unit tests on the pause and resume of the harness state; e2e on the endpoints with a declared tool).
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
