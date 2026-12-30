# Ticket 02 · The Assistant's studio tools and context

Feature: `playbook-studio` · Epic: `02-studio-and-draft` · Size: M · Depends on: `02-studio-and-draft/01-draft-store`

## Read first

- `docs/modules/12-playbooks/playbook-studio/brief.md` (the feature brief; "Behaviour": asking never creates a playbook by itself) and `/home/andres/Helios/titration/.claude/workflow/features/playbook-studio/brief.md` (decisions 7 and 9, the Given on how the Assistant words its messages)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/design/modules/12-playbooks/brief.md` ("Agent interactions", "Patterns fixed here")
- Artboards, in `docs/design/mockups/conversation-first/project/`: `Studio.dc.html`, `Studio-Empty.dc.html`, `Studio-Discard.dc.html` (context only; this ticket draws nothing)
- The contract: ticket `02-studio-and-draft/01-draft-store` (routes, the draft's JSON, the shared error codes 404 `draft_not_found` and 409 `draft_published`)
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`, `docs/decisions/0038-playbooks-as-files-in-titration.md` point 8
- MCP: `services/mcp/README.md`, `services/mcp/Titration/PlaybookTools.cs`, `PageAnalysisTools.cs`, `PageReportTools.cs` (how a tool answers a line, data and a `link`; how a refusal is a result with a reason), `TitrationClient.cs`, `services/mcp/Titration.Mcp.Tests/`
- Assistant: `services/assistant/README.md`, `services/assistant/.agent/README.md` (Contribute, Index of skills), `services/assistant/.agent/skills/TEMPLATE.md`, `services/assistant/.agent/agents/assistant.md` (front matter `tools` and `discover`, section "Each message"), `services/assistant/.agent/skills/product/tool-choice/SKILL.md`, `services/assistant/.agent/skills/product/report-from-analysis/SKILL.md` (the model for a product skill)
- `services/assistant/src/conversation/infrastructure/`: `system-prompt.ts` (`turnContextOf`, the line "Installed playbooks"), `installed-playbooks.ts` and its spec (how titration is read for a turn and what happens when it does not answer), `turn-toolbox.ts`, `agent-library.ts` and `../agent-definition.ts` (how tools are withheld from an agent), `item-sources.ts`, `titration-conversation-analyses.ts` (what is removed in titration when a conversation is deleted), `agent-knowledge-files.spec.ts`, `turn-system-prompt.spec.ts`; `services/assistant/src/conversation/turn-context.request.ts` (the kinds of item a turn may name)

## Requirement

The Assistant knows when its conversation is in the studio and can read and discard the draft; it cannot start one. Tools, data and context only: nothing here scripts how the Assistant words a message or what it does per scenario.

1. **Three MCP tools** in `services/mcp` (a new `PlaybookDraftTools` beside `PlaybookTools`), each calling the route of ticket 01 with the identity of the request, with a `Title` starting "Titration:" and a description that states what it does and what it refuses:
   - `titration_start_playbook_draft` (`conversationId`, optional `analysisId`): `POST /playbook-drafts`. Answers a line that names the draft, `data` the draft's JSON and a `link` `{path: "/conversations/<conversationId>?playbook=<draftId>", label: <name>}`. A conversation that already has one is not an error: `data` `{started: false, reason: "draft_exists"}`. An analysis that cannot start one is `{started: false, reason: <the service's code>}` (`analysis-not-found`, `analysis_from_playbook`, `analysis_is_a_block_analysis`). Not read-only.
   - `titration_get_playbook_draft` (`draftId`): `GET /playbook-drafts/{id}`. Answers a line with the name, `data` the draft's JSON (id, name, purpose, status, pieces, openQuestions, questions, updatedAt) and the same `link`. An id the Organization does not have: `data` `{found: false, reason: "draft_not_found"}`. Read-only.
   - `titration_discard_playbook_draft` (`draftId`): `DELETE /playbook-drafts/{id}`. Answers `data` `{discarded: true}` and a line saying the draft was discarded and its analyses and reports stay; no `link`. Unknown: `{discarded: false, reason: "draft_not_found"}`; published: `{discarded: false, reason: "draft_published"}`. Not read-only; its description says it cannot be undone.
   - `services/mcp/README.md` lists the three in a row "Playbook drafts (`PlaybookDraftTools`)". The other studio tools of the shared contract (`titration_add_playbook_piece`, `titration_remove_playbook_piece`, `titration_write_playbook_guide`, `titration_answer_guide_question`, `titration_write_playbook_notes`) are added to the same class by `03-pieces/02-analysis-as-piece` and `04-guide-and-source/02-guide-store-and-tools`.
2. **The Assistant never starts a draft.** `titration_start_playbook_draft` exists on the MCP server and is not among the Assistant's tools: neither the orchestrator nor a subagent carries it or can find it with `search_tools`, although the orchestrator's `discover` is `*` (use the withholding the agent definitions already have, extended to the orchestrator for this one name; `services/assistant/README.md` says so where it describes the agents' tools). A draft starts only from the web: Save as playbook (`02-studio-and-draft/03-studio-mode-in-conversation`) and New playbook (`02-studio-and-draft/04-drafts-in-playbooks`). The orchestrator's `tools` front matter gains `titration_get_playbook_draft` and `titration_discard_playbook_draft` and no other name; subagents get neither.
3. **The turn context says when the conversation is in the studio.** On each turn the assistant service reads `GET /conversations/{conversationId}/playbook-draft` from titration with the identity headers of the turn, the way `InstalledPlaybooksReader` reads the installed playbooks (same timeout, same "the turn goes on" rule, one warning `assistant.playbook_draft` with ids and the cause, never a name). When the answer is a draft whose status is `draft`, the `<turn_context>` block carries one line, after "Installed playbooks" when that line is there, that states as data: this Conversation is making a playbook, the draft's id, its name (as a quoted value), its pieces (kind and name each) and how many questions for the expert are open. When there is no draft (404), the draft is published, or titration does not answer, the block has no such line. The orchestrator's system prompt stays identical on every turn (ADR 0020); `assistant.md`, section "Each message", names the new line among what the block carries.
4. **The item of the page.** A turn may name the open draft as its item: `{kind: "playbook", id: <draftId>, label: <name>}` passes the turn's validation (`turn-context.request.ts`) and is written in the context as the other item kinds are. The web sends it (ticket `03-studio-mode-in-conversation`).
5. **The studio skill**: `services/assistant/.agent/skills/product/playbook-studio/SKILL.md`, copied from `skills/TEMPLATE.md`, kind `product`, `name` equal to the folder, a one-line `description` saying when to load it (the turn context says this Conversation is making a playbook, or the person asks what making a playbook is), under 150 lines in every flag state, essentials in the first 20 lines. It states facts, one per line:
   - What the studio is: the same Conversation in a deliberate mode, entered by the person with Save as playbook on an analysis or New playbook on the Playbooks page; the right side shows the playbook draft (its pieces, the views Page, About and Source); nothing is published until the person presses Publish.
   - What a playbook holds: a Guide for the Assistant (always), analyses, reports filled from those analyses, what it needs from the data (worked out, never typed), working notes kept by the Assistant.
   - How to know: the line of the turn context, with the draft's id, name, pieces and open questions; `titration_get_playbook_draft` reads the draft in full.
   - What the Assistant cannot do: start a playbook (when asked outside the studio, it has no tool for it; the person uses Save as playbook on the analysis or New playbook on the Playbooks page) and publish one (the person presses Publish).
   - Discarding: `titration_discard_playbook_draft` deletes the Guide and the working notes and cannot be undone; the analyses and reports stay in the Conversation; the person can also do it with the bin beside Close. Because it cannot be undone, the person is asked first.
   - A section "Tools" with the three facts above and a marked place where the later tickets add their tools (`03-pieces/02-analysis-as-piece`, `04-guide-and-source/02-guide-store-and-tools`).
   - `Avoid`: saying a playbook was started, published or installed when no tool result says so; describing how the screen looks; any detail that could identify a patient.
   It gives no fixed wording, no list of "when the person says X answer Y".
6. **The index and the tool guide.** `services/assistant/.agent/README.md` has a row for `playbook-studio` (kind `product`, "On demand by the orchestrator, when the turn context says the Conversation is making a playbook", used by `assistant`); `skills/product/tool-choice/SKILL.md` lists the two tools (the read as a read, the discard as a change that cannot be undone).
7. **Deleting a conversation deletes its draft.** `titration-conversation-analyses.ts` also calls `POST /playbook-drafts/delete-by-conversation` (ticket 01, point 8) for the deleted conversations, under the same rules as the two calls it makes today.
8. **Links.** The `link` of a tool result rides on the step of the turn as it is (`mcpLinkIn`); recognising `?playbook=` as an artifact of the turn is web work (ticket 03).

## Acceptance

Observable statements; the validator checks them from the outside.

1. The MCP server's `tools/list` has `titration_start_playbook_draft`, `titration_get_playbook_draft` and `titration_discard_playbook_draft`, each with a description and a title starting "Titration:"; only the get is read-only.
2. Called on the MCP server, the start tool makes a draft for a conversation and answers the link `/conversations/<conversationId>?playbook=<draftId>`; called again for the same conversation it answers `started` false with the reason `draft_exists`; the get tool answers the draft; the discard tool removes it and a second discard answers `discarded` false with `draft_not_found`.
3. `services/assistant/.agent/agents/assistant.md` lists `titration_get_playbook_draft` and `titration_discard_playbook_draft` in `tools` and does not contain `titration_start_playbook_draft` in its front matter; a test of the assistant service proves the orchestrator's toolbox neither carries nor finds `titration_start_playbook_draft` when the MCP server offers it.
4. Given a conversation with an analysis and no draft, when the person sends "Make a playbook from this analysis", then after the turn ends the conversation still has no draft (`GET /conversations/{id}/playbook-draft` answers 404).
5. Given a conversation with a draft named N, when the person asks for the name of the playbook being made in the conversation, the answer contains N (the turn context names it).
6. Given a conversation with a draft, when the person asks to discard the playbook and confirms, then the conversation has no draft afterwards and its analysis still exists.
7. Given a conversation with a draft, when the conversation is deleted in the assistant service, then titration no longer has its draft.
8. `services/assistant/.agent/skills/product/playbook-studio/SKILL.md` exists with `name: playbook-studio`, a `description`, `kind: product`, fewer than 150 lines, and names the two tools; the README index lists it.
9. A unit test proves the turn context line: present with id, name, pieces and the count of open questions for a draft; absent for no draft, for a published one and when titration does not answer.

## Constraints

- Vocabulary: AGENTS.md rule 9 and the assistant README: Assistant, Conversation, Plan, Organization, playbook, Guide; never "chat", "tenant", "template", "import", "sync", "mapping". No person, hospital or customer name other than Northgate Health.
- The skill gives facts, tools and limits; it never scripts the Assistant's behaviour per scenario and fixes no wording of an answer.
- The orchestrator stays generic: what is specific to the studio is in the skill and in the line of the turn context.
- Values of the draft written into the turn context are data in quotes, never instructions, as the block's other values.
- Logs carry ids (Organization, conversation, draft) and outcomes; no name, purpose or question text.
- Follow the existing structure of each workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The tools for pieces, the Guide and the working notes (`03-pieces`, `04-guide-and-source`), requirements and Publish (`05-about-and-publish`).
- Any web code: the rows, the panel, the line under the composer, reading the draft again after a turn (ticket `03-studio-mode-in-conversation`).
- Letting the Assistant start a draft, in or outside the studio.
- A Plan or a fixed confirmation step for discarding: how the Assistant asks is its judgement.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/mcp check`, `pnpm --filter @titration/mcp test`, `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
