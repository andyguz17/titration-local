# Ticket 04 · Agents declared in files

Feature: `analysis-assistant` · Epic: `01-agent-knowledge` · Size: L · Depends on: `01-agent-knowledge/02-skills-by-page-and-on-demand`, `01-agent-knowledge/03-deferred-tools-and-search`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 4, 6, 8)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0010-strands-harness-for-the-assistant.md` (a harness default that does not fit is replaced with an SDK component, never by forking)
- `services/assistant/src/conversation/instructions.md` (the current base prompt), `infrastructure/harness-agent-factory.ts`, `strands-assistant-harness.ts`, `strands-event-mapper.ts`, `turn-observer.ts`, `src/conversation/assistant-event.ts`, `send-turn/turn-event.ts`, `src/config/app-config.ts` (`ASSISTANT_MODEL_ID`, `ASSISTANT_MODEL_EFFORT`, `ASSISTANT_MODEL_MAX_TOKENS`), `src/capabilities/`
- `services/assistant/src/conversation/tools/README.md` (as updated by ticket 03)
- `apps/web/src/shell/AssistantWorking.tsx` (the working line "Consulting <tool>…")
- `services/assistant/README.md`, "Configuration", "Layout"

## Requirement

Agents are Markdown files under `services/assistant/.agent/agents/<id>.md`: YAML frontmatter and the instructions as the body. The id is the file name.

Frontmatter: `name` (shown to people), `description` (one line, shown to the orchestrator as the delegate tool's description), `model` (a model id; absent means `ASSISTANT_MODEL_ID`), `effort` (absent means `ASSISTANT_MODEL_EFFORT`), `skills` (ids added to the agent's prompt at start), `tools` (fixed patterns), `discover` (searchable patterns).

- `assistant.md` is the orchestrator: its body replaces `instructions.md`, which is deleted. The service refuses to start without it, naming the path. Its frontmatter `tools` must include `search_tools`; `delegate_*` is added for it by the service.
- Every other file becomes a local tool `delegate_<id>` with input `{ task: string, context?: string }`: the task in the orchestrator's words and anything it already knows that the subagent needs. The subagent runs inside the same turn with its own model, effort, skills, fixed and discoverable tools, the turn's context block and page guide, and the same identity. It answers `{ text, sources? }`; the orchestrator receives the text as the tool result and the sources are forwarded to the turn's sources like any tool's.
- Subagents never see `confirm_plan` nor `delegate_*`, whatever their file says (the service strips them and logs it once at start).
- Events produced while a subagent runs carry `agent: "<id>"` (`thinking`, `tool.started`, `tool.finished`, `tool.failed`, `skill`). The web's working line reads `Working: <name> · consulting <tool label>…` while one of those is in progress, and `Working: <name>…` without a tool. Steps stored in the turn keep `agent` so `GET /conversations/:id` shows who did what.
- `GET /capabilities` lists `agents: [{ id, name, model, skills, tools: { fixed: [...], discover: [...] } }]`, the orchestrator first.
- The README documents the frontmatter, the folder and the rule that no prompt text lives in TypeScript.
- A `page-explainer.md` file exists so the mechanism is verifiable: Haiku 5.5 (`claude-haiku-5-5`), skills `titration-overview` and every `page-*` present, tools `describe_page` and `read_analysis` (they may not exist yet; a pattern that matches nothing is fine), body: explain the page or the concept asked, in plain words, two to five sentences, never change anything.

## Acceptance

1. Given the service started, when `GET /capabilities` is read, then `agents` lists `assistant` with model `claude-sonnet-5-5` first and `page-explainer` with model `claude-haiku-5-5`, and `tools` lists `delegate_page-explainer` with `exposure: "fixed"`.
2. Given a turn "Delegate to the page explainer: in two sentences, what is an analysis in Titration?", when the stream is read, then it has `tool.started` with name `delegate_page-explainer`, at least one later event with `"agent":"page-explainer"`, a `tool.finished` for it, and a final answer.
3. Given that turn, when the `assistant.model` log lines are read, then one has `agent: "page-explainer"` and `model: "claude-haiku-5-5"` and another has `agent: "assistant"` and `model: "claude-sonnet-5-5"`.
4. Given a unit test with an agent file whose `tools` lists `confirm_plan`, when the agents load, then the subagent's tool set has no `confirm_plan` and a warning is logged with the agent id.
5. Given `.agent/agents/assistant.md` missing, when the service starts, then it exits naming the path.
6. Given the web open during acceptance 2, when the person watches the dock, then the working line reads `Working: Page explainer…` while the subagent runs.

## Constraints

- `assistant.md`'s frontmatter in this ticket: `model: claude-sonnet-5-5`, `tools: [search_tools, confirm_plan]`, `discover: ["*"]`; its body is the current `instructions.md` text unchanged except the heading; ticket 05 rewrites the body.
- `confirm_plan` does not exist until epic 03 ticket 02; a fixed pattern that matches nothing is fine and does not warn.
- One agent per file; no agent defined in code; no prompt text in TypeScript.
- Model ids are configuration or frontmatter; the harness is not forked (ADR 0010).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The content of the page guides and the orchestrator's final instructions (ticket 05); `block-author` (epic 04 ticket 03).
- Parallel subagents; a subagent calling another.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `pnpm --filter @titration/assistant test`, `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
