# Ticket 01 · Turn selection contract

Feature: `assistant-selection-ask` · Epic: `02-selection-context-and-starters` · Size: L · Depends on: `01-selection-bar/03-conversation-about-selection`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-selection-ask/brief.md` (decision 2, 6 and the "given" paragraph on PHI)
- `docs/decisions/0018-assistant-contract.md` (the whole ADR and its amendments; this ticket adds one)
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` (the person's experience: the Assistant reads the page itself)
- `AGENTS.md` (rules 1, 2, 8, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/src/conversation/turn.ts` (`TurnContext`, `TurnItem`), `turn-context.request.ts` (`pageContextFrom`, `CONTEXT_SHAPE`, `invalid_body`), `conversation.ts` (`ConversationSummary`), `infrastructure/postgres-conversation-store.ts` (`SELECT_CONVERSATIONS`, `first_context`)
- `services/assistant/src/conversation/send-turn/send-turn.handler.ts` (how the context reaches the model: the page and item blocks) and `assistant-telemetry.ts` (`assistant.turn` fields)
- `services/assistant/test/conversation.e2e-spec.ts`
- `apps/web/src/services/assistant/assistant.contract.ts`, `apps/web/src/stores/assistant.ts` (`contextOf`, `ask`, `askHere`), `apps/web/src/stores/assistant.types.ts`

## Requirement

The selection travels with the turn and comes back in the summaries.

Service:
- `TurnContext` gains `selection?: TurnSelection` with `TurnSelection = { kind: string; id: string; label: string; excerpt: string | null }`. Validation at the edge in `turn-context.request.ts`: `kind` matches `^[a-z][a-z0-9-]{0,39}$`, `id` 1 to 200 characters, `label` 1 to 200, `excerpt` absent, null or 1 to 500 characters; anything else is refused with the existing 400 `invalid_body` and a message naming the field; `CONTEXT_SHAPE` documents it. Unknown fields inside `selection` are dropped like elsewhere.
- Stored with the turn in `turns.context` (jsonb already; no migration). Resume and continue carry it like the rest of the context.
- The model receives the selection as one more context block after the page and item blocks: kind, id, label and the excerpt verbatim, with the instruction that it is what the person selected and that the block can be read through the page tools.
- `ConversationSummary` gains `selection: { kind, id, label } | null` from the first turn's context (same mechanism as `page` and `item`; never the excerpt). `GET /conversations` and `GET /conversations/:id` expose it.
- Logging: `assistant.turn` gains `selectionKind` (and nothing else of the selection). The label and the excerpt never reach a log, a trace or an error message.
- ADR 0018: an amendment section "Selection as context" dated 2026-10-26 with the shapes above and the reason (decision 2 of the brief).

Web:
- `assistant.contract.ts` mirrors `TurnSelection` on `TurnContext` and `selection` on `ConversationSummary`.
- `contextOf` takes the Conversation's selection (ticket 01/03) and puts it in `context.selection` without the anchor; every path that sends a turn (`ask`, `askHere`, `draftHere`, `retry`, `answer`, `continuePlan`, `decide`) sends it while the Conversation has one. After `detachSelection` the next turns carry none.
- `loadConversations` keeps the summaries' `selection`, so a Conversation reopened from All conversations shows its chip again.

## Acceptance

1. Given a turn posted with `context.selection` `{kind: "text", id: "b8", label: "Selected text", excerpt: "A sentence"}`, when the turn is stored, then `GET /conversations/:id` returns it verbatim inside the turn's `context`.
2. Given a turn posted with `selection` lacking `id`, or with `kind` `"Text Kind"`, or with an excerpt of 501 characters, then 400 `invalid_body` and the message names `selection`.
3. Given a Conversation whose first turn had a selection, when `GET /conversations` is called, then its summary has `selection` `{kind, id, label}` and no `excerpt`; a Conversation without one has `selection: null`.
4. Given a turn with a selection, when the model is called, then the prompt (unit test on the handler's context blocks) contains the excerpt once and the kind and id; the `assistant.turn` log line has `selectionKind` and does not contain the label or the excerpt.
5. Given the web's active Conversation has a selection, when a turn is sent, then the request body's `context.selection` is `{kind, id, label, excerpt}`; after removing the chip, the next body has no `selection`.
6. Given summaries with `selection`, when All conversations lists them and one is opened, then the composer shows the chip with its label.
7. `pnpm --filter @titration/assistant check|test|test:e2e` and `pnpm --filter @titration/web check|test` are green; ADR 0018 has the amendment.

## Constraints

- Prefer adding over modifying: existing consumers of `TurnContext` and `ConversationSummary` keep working with `selection` absent or null (backend skill, "Investigate first"; list them in the report under "Side effects checked").
- Validation at the edge with the existing error code; typed, no literal ports.
- No PHI in logs, traces, errors, fixtures: the e2e fixtures use a neutral excerpt.
- Vocabulary: Conversation, Assistant; the field is `selection`, never "highlight" or "quote".

## Out of scope

- The catalog (ticket 02), the starters in the Conversation (ticket 03), the marker (epic 04).
- Any change to how the model answers.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check`, `test`, `test:e2e` and `pnpm --filter @titration/web check`, `test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched and the consumers checked.
