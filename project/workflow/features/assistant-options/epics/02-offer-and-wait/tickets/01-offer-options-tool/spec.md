# Ticket 01 · Offer options: the tool and the wait

Feature: `assistant-options` · Epic: `02-offer-and-wait` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/brief.md` (decisions 1, 4, 8, 9, 10)
- `services/assistant/README.md` (Send a turn, Client tools, Confirmations, Questions, Turn, Database)
- `services/assistant/src/conversation/tools/README.md`, `tools/index.ts`, `tools/ask-person.ts`, `tools/ask-person.spec.ts`
- `docs/decisions/0018-*.md` (the amendments on pause and resume and on questions), `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md`
- `services/assistant/src/conversation/turn.ts`, `assistant-event.ts`, `confirmation.ts`, `waiting-turn-closer.ts`
- `services/assistant/src/conversation/infrastructure/client-tools.ts`, `waiting-state.ts`, `turn-toolbox.ts`, `harness-agent-factory.ts`, `postgres-conversation-store.ts`
- `services/assistant/src/conversation/send-turn/turn-recorder.ts`, `turn-event.ts`, `get-conversation/`
- `apps/web/src/services/assistant/assistant.contract.ts` (the consumer; changed by ticket `03-options-in-the-page/03`)

## Requirement

Use case: Offer options. The Assistant gets a local tool, `offer_options`, built the way `ask_person` is, that stops the turn and waits for the person.

The offer, as it crosses workspaces (assistant service → web → page frame), has one shape everywhere:

- `analysisId`: the page analysis the options are for.
- `question`: the heading, 1 to 120 characters after trimming.
- `lede`: the line under it, 1 to 200 characters after trimming.
- `after`: the block of the page after which the options are shown and would be added, named the way the product already names a block of a page (the block reference that a version's `blocks` and the frame's single-block load use); `null` means the end of the page.
- `options`: 2 to 6 items, each `id` (unique in the offer), `name` (1 to 60 characters), `bestFor` (1 to 90 characters) and `source` (the JSX of one block of a page, written with the page kit and `useCalculation` over calculations the analysis already has).

The answer to an offer is one of: `{ kind: "chosen", ids: [...] }` with at least one id of the offer, `{ kind: "cancelled" }`, or words typed in the composer.

- A valid call interrupts the turn. The turn is stored `waiting` with `waitingFor` of kind `options` carrying the call id and the whole offer. The stream sends one `options` event with the offer and then `paused` with reason `options`. Reading the conversation returns the same `waitingFor`, so a reload shows the same offer.
- An invalid call (fewer than 2 or more than 6 options, an empty or too long text after trimming, a repeated id, no page analysis with that id in the turn's context) fails as a tool error the Assistant can read; nothing is stored and nothing is streamed to the person.
- The tool exists only for the orchestrator, never for a subagent, and only in a turn whose context has an analysis open on the right. Its label in the list of steps is "Offering options".
- Offering writes nothing to Titration: no page, no calculation, no version.
- A new message while the offer waits and that is not its answer follows the existing rule for a waiting turn (ticket 02 defines the answer in words).

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a scripted model that calls `offer_options` with three valid options, when the turn runs, then the stream carries `options` followed by `paused` with reason `options`, and the stored turn is `waiting` with `waitingFor.kind` `options` and the three options.
2. Given that turn, when the conversation is read again, then `waitingFor` is returned unchanged.
3. Given a call with one option, or seven, or a 61-character name, then the tool fails, the turn is not `waiting` and no `options` event was sent.
4. Given a subagent, then `offer_options` is not among its tools; given a turn with no analysis open, then it is not among the orchestrator's tools.
5. The service README documents the tool, the `options` event, the `options` kind of wait and its fields.

## Constraints

- No migration: `waiting_for` is JSON.
- Texts are trimmed before they are measured and stored, as `suggest_next` does.
- Logs carry conversation, turn and call ids and the count of options; never the option sources, names or the person's words.
- No prompt text in TypeScript beyond the tool's own description.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The answer to the offer and the resume (ticket 02).
- Checking that an option draws (ticket 03).
- The rule of when to offer (ticket `04-choose-and-precise/01`).
- Anything in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
