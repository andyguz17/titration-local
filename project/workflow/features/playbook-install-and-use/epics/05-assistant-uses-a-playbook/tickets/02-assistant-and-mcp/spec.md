# Ticket 02 · The Assistant is told which playbooks are installed

Feature: `playbook-install-and-use` · Epic: `05-assistant-uses-a-playbook` · Size: M · Depends on: `05-assistant-uses-a-playbook/01-titration-playbook-for-the-assistant`

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md` (Behaviour: "used silently when a question fits"; scenarios S4 to S6; the last Planning note)
- `.claude/workflow/features/playbook-install-and-use/brief.md` ("Contracts fixed here": `GET /playbooks/installed`, `GET /playbooks/{id}/guide`, `titration_read_playbook`, the playbook origin; Scope Out: offering to install inside a Conversation, never)
- `AGENTS.md` (rules 2, 9, 12, 13, 20)
- `docs/decisions/0020-*.md` with its 2026-11-18 amendment (the system prompt is the same on every turn; the turn's context opens the person's message), and the ADR written by `01-decision-and-authoring/01-adr`
- `services/assistant/src/conversation/infrastructure/organization-clock.ts` and `organization-clock.spec.ts` (the per-turn read to imitate: headers, 3 second timeout, fallback, one warning)
- `services/assistant/src/conversation/infrastructure/strands-assistant-harness.ts` (where the clock line is read once per turn and kept for a resumed turn) and `strands-assistant-harness.spec.ts`
- `services/assistant/src/conversation/infrastructure/system-prompt.ts` (the `<turn_context>` block), `system-prompt.spec.ts`, `turn-system-prompt.spec.ts` (where the unchanged-prompt test goes)
- `services/assistant/src/conversation/conversation.module.ts`, `harness-agent-factory.ts`, `mcp-tool-source.ts`
- `services/assistant/.agent/agents/assistant.md` (front matter `tools` and `discover: ["*"]`; the section "Each message" that lists what the turn context holds)
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md` (line 68), `services/assistant/.agent/README.md` ("Index of skills"), `agent-knowledge-files.spec.ts`, `prompt-flag-files.spec.ts`
- `services/assistant/README.md` (the paragraph on `POST /conversations/{id}/turns`, which describes the context line by line)
- `services/mcp/Titration/PageAnalysisTools.cs` as ticket 01 left it (the two tools this ticket describes in the skill)

## Requirement

Each turn of the Assistant knows which playbooks the Organization has installed, and the Assistant's written knowledge describes the two tools that work with a playbook. Nothing tells the Assistant which playbook answers which question: it is given the list, each playbook's own "when to use" line and the tools, and judges for itself.

1. **Installed playbooks in the turn context.** When a turn starts, the assistant service reads `GET /playbooks/installed` from Titration with the turn's four identity headers and a 3 second timeout, exactly as it reads the clock, once per turn. The orchestrator's `<turn_context>` block names each installed playbook with its id, name, version and when to use. A turn resumed after a pause keeps what it started with.
2. **Fallback.** When Titration does not answer in time, answers other than 200, answers something unusable, or no Titration address is configured, the turn goes on with no playbooks named and one structured warning is logged.
3. **The system prompt does not move.** The orchestrator's system prompt is identical on every turn whether or not a playbook is installed (ADR 0020, 2026-11-18 amendment): the playbooks are in the turn context only.
4. **The skill text.** `.agent/skills/product/analysis-page/SKILL.md` and the skills index stop saying the origin is always the Assistant. They describe what `titration_read_playbook` does (returns an installed playbook's Guide, its working notes and its analyses by name) and what `titration_create_page_analysis` does with a playbook origin (Titration copies that analysis's page and calculations into the new analysis and records the playbook and its version; the page is not sent) and with the origin `assistant`.
5. **The tools reach the model.** `titration_read_playbook` and the playbook origin of `titration_create_page_analysis` reach the model through the existing MCP discovery; no new wiring in the assistant service.

## Acceptance

1. Given Titration answers `GET /playbooks/installed` with two playbooks, when a turn starts, then the orchestrator's `<turn_context>` holds one line `Installed playbooks: ` followed by an entry per playbook, joined by `; `, each `"<name>" (id "<id>", version "<version>", when to use: "<whenToUse>")` with every value written as a JSON string, placed after the documents lines and before the page guide line.
2. Given Titration answers an empty list, then the block has no `Installed playbooks` line and no warning is logged.
3. Given Titration does not answer within 3 seconds, answers a status other than 200, answers a body without a usable list, or no Titration address is configured, then the turn runs to its end with no `Installed playbooks` line, and exactly one warning `assistant.playbooks` is logged with `organizationId`, `conversationId`, `turnId`, `correlationId` and `cause` (`not-configured`, `status-<code>`, `invalid-body` or the error name), never a body, a name or a "when to use" text.
4. The read is made once per turn with `X-Organization-Id`, `X-User-Id`, `X-User-Role` and the correlation header of the turn; a turn resumed after a pause makes no second read and carries the same line.
5. A test asserts that the orchestrator's system prompt is byte for byte the same for a turn with no playbook installed and a turn with one installed, and that the playbook's name appears only in the turn context.
6. `analysis-page/SKILL.md` no longer contains "always, until playbooks exist"; it names `titration_read_playbook` and both origins of `titration_create_page_analysis` and says what each does. The row of `analysis-page` in `.agent/README.md` agrees with it. Neither file, nor `assistant.md`, contains the id or name of any playbook, or a sentence of the form "when the question is about X, use playbook Y".
7. `assistant.md` keeps `discover: ["*"]`; its section "Each message" lists the installed playbooks among what the turn context holds. Given the MCP gateway of ticket 01, the tools the orchestrator can find include `titration_read_playbook`.
8. Given `example-lab-reports-by-status` installed and the stack running with the model, when the playbook's first question is sent in a new Conversation, then the analysis that opens reads "from the playbook" followed by the playbook's name, and its stored `origin.kind` is `playbook`. Given it is removed and the same question is sent in another new Conversation, then the analysis reads "made by the Assistant, no playbook" and the Conversation holds no link to `/playbooks`.

## Constraints

- Owner rule, binding: the Assistant's behaviour is never scripted per case. This ticket decides what the Assistant is given (context, tools, the description of the tools). It writes no rule about when a playbook must be used, no wording for the Assistant's answers, no test on the Assistant's sentences.
- Organization scoping: the read carries the Organization of the turn and nothing is cached across Organizations or across turns. A test shows two turns of two Organizations each get their own list.
- The "when to use" text and the names are data written by a playbook's author: they enter the block as JSON strings, like every other value there, and are never logged.
- ADR 0020: the system prompt (the agent file, the page guides, the on-demand skills catalog) is not built from anything per turn or per Organization.
- Vocabulary of AGENTS.md rule 9 in the skill, the agent file and the README: Assistant, Conversation, Organization, playbook; never "chat", "tenant", "mapping", "import", "sync".
- The skill and the agent file never tell the Assistant to offer installing a playbook, and never link to the Playbooks page.
- Decisions taken here, each the simplest reading of the brief:
  - (analyst) The line format of acceptance 1, and its place in the block.
  - (analyst) With nothing installed the line is absent, the same as when the read fails; only the failed read logs.
  - (analyst) Only the orchestrator's turn context names the playbooks; a subagent's context does not (only the orchestrator holds the analysis tools).
  - (analyst) The warning event is `assistant.playbooks`, with the fields and causes of `assistant.clock`.
  - (analyst) `assistant.md` front matter is not changed: `titration_create_page_analysis` is already in `tools`, and `titration_read_playbook` is found through `discover: ["*"]`. Only the sentence that lists what the turn context holds changes.
  - (analyst) The reader takes the list wrapper ticket 01 serves (`{ "playbooks": [...] }`) and drops an entry that lacks any of the four fields as `invalid-body` for the whole read.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Anything in `services/titration` or `services/mcp` (ticket 01). If a tool description there is wrong, report it; do not edit it.
- The web. The origin line of the analysis panel already exists.
- The question groups on Start (`conversation-playbook-questions`); Start keeps saying "No playbooks".
- A subagent that reads playbooks, a cache of the installed list, a new local tool.
- Any instruction, example or test about which question fits which playbook.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass: the reader (listed, empty, timeout, non-200, invalid body, not configured, the headers sent, the warning's fields, two Organizations); the context block (the line, its place, its absence, JSON strings); the harness (one read per turn, kept on resume, orchestrator only); the unchanged system prompt of acceptance 5; the knowledge-file specs for the changed skill and index.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- `services/assistant/README.md` describes the new context line, the read, its fallback and the `assistant.playbooks` warning beside the clock's; `.agent/README.md` index updated.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
