# Ticket 04 · Links to things of the product, and saying what the data cannot answer

Feature: `conversation-page` · Epic: `02-assistant-in-a-conversation` · Size: S · Depends on: `02-assistant-in-a-conversation/01-conversation-page-kind`

## Read first

- `docs/modules/01-conversation/conversation-page/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/brief.md` (the rows "Cannot answer" of "Settled by logic" and "Links in an answer open inside the product" of the scope; "How the Assistant words an answer per case" is out)
- `/home/andres/Helios/titration/.claude/workflow/features/conversation-page/epics/02-assistant-in-a-conversation/epic.md`, scenario S4 and "Notes for the tickets"
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0018-assistant-contract.md` (questions, the stored turn's `answer` and `sources.items[].href`) and `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (agent files, what the orchestrator carries)
- `services/assistant/.agent/agents/assistant.md`: the section "Asking the person" (the paragraph that starts "**A request that cannot be done as asked**") and the closing list with "If you do not know or cannot do something, say so plainly."; the section on a Plan's block that keeps failing ("Run 3 fails", "Stop here")
- `services/assistant/src/conversation/tools/ask-person.ts` (the description of `ask_person`, which repeats the same rule)
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (the tests that pin sentences of the agent files, among them "teaches the orchestrator to ask, never answer in prose, a request that cannot be done as asked") and `prompt-flag-files.spec.ts`
- `services/mcp/Results/ToolResult.cs` (`ToolLink.Path`), `services/assistant/src/conversation/turn.ts` (`TurnLink`, `TurnItemSource.href`) and `services/assistant/src/conversation/infrastructure/item-sources.ts`: where the addresses a tool returns come from
- `services/assistant/README.md` (the paragraph "Questions")

## Requirement

Two changes to what the Assistant is told. Both state what exists and what is allowed; neither scripts an answer.

1. **Links.** The Assistant's instructions say how to write a link to a thing of the product it names in an answer: a Markdown link whose address is inside the product and starts with `/`, taken from what a tool returned (a tool's link path, the `link` of a step, the `href` of an item) and never made up. The forms that exist: `/analyses/<id>`, `/reports/<id>`, `/tasks?task=<id>`, `/data/sources`, `/data/sources?source=<id>`, `/data/transforms?transform=<id>`. When no tool gave an address for a thing, the Assistant names it without a link.
2. **What the data cannot answer.** The rule that a request that cannot be done as asked "is always asked with `ask_person`, never answered in prose", with 2 to 4 options and one that stops ("Stop here"), is removed from `assistant.md`, and the sentence of the `ask_person` tool description that says the same is removed with it, so the two do not contradict each other. "If you do not know or cannot do something, say so plainly" stays. The Assistant is free to answer in text that the data cannot answer and to link what it names; what it says is its judgement.

What stays as it is: `ask_person` itself and its general rule ("only when a step cannot continue without the person"), its options, and the rules for a block that keeps failing inside an accepted Plan ("Continue without it", "Stop here").

No template for a cannot-answer answer is added: no fixed order, no fixed sentences, no list of what to offer.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A turn asked from a conversation with "Which collectors have the most contaminated blood cultures?" ends with `done`: the stream carries no `question` event and no `paused` event, and the stored turn has `status` `answered` and `waitingFor` `null`.
2. The `answer` of that turn contains at least one Markdown link whose address starts with `/`.
3. In the answers of this ticket's turns, no Markdown link has an address that is neither inside the product (starting with `/`) nor a full `http` or `https` address.
4. `assistant.md` no longer contains "A request that cannot be done as asked" nor a rule that such a request is always asked with `ask_person`; it still contains "If you do not know or cannot do something, say so plainly" and the Plan's "Stop here" for a block that keeps failing; it names the six address forms above (the tests of the agent files show it).
5. The description of `ask_person` no longer says to use it instead of a prose reply when a request cannot be done as asked (`GET /capabilities` cannot show a description, so a test of the service shows it).

## Constraints

- `AGENTS.md` rule 9: Assistant, Conversation, Plan, Organization, source, transform (never "mapping"), never "chat".
- `AGENTS.md` rule 11: no code path enforces how an answer is written; this ticket changes instructions and one tool description only.
- `AGENTS.md` rule 12: nothing new is logged; no answer text reaches a log.
- `AGENTS.md` rule 20: the tests that pinned the removed rule are rewritten to the new one (the rule is gone, "say so plainly" stays, the address forms are named), not kept beside it.
- No change to the contract: no event, field, tool or schema is added or removed. `services/assistant/README.md` is corrected only where it repeats the removed rule.
- No migration. Nothing is migrated for old stored data: everything stored is wiped on deploy.
- The agent file stays within the rules its tests keep (prompt flags, sections); follow the existing structure and do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Opening a link inside the product when the person presses it: `01-ui-parts/04-in-product-link` and `04-the-whole-answer/02-links-and-data-date-line`.
- Suggestions and their tool: `02-assistant-in-a-conversation/03-suggestions-in-a-turn`.
- The page guide of the conversation: `02-assistant-in-a-conversation/01-conversation-page-kind`.
- "Where does this come from?" on a number: `conversation-number-source`.
- Any wording of an answer, for this case or another.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
