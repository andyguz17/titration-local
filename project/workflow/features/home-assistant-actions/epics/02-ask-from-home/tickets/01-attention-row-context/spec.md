# Ticket 01 · A Home row as context of the Conversation

Feature: `home-assistant-actions` · Epic: `02-ask-from-home` · Size: M · Depends on: none

## Read first

- `docs/modules/01-home/home-assistant-actions/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/home-assistant-actions/brief.md` (decisions that replace its stale parts)
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0018-*` (`context.selection {kind, id, label, excerpt?}`, `GET /catalog?page=&selection=`)
- `services/assistant/README.md`, `src/conversation/turn-context.request.ts`, `src/conversation/catalog-command.ts`, `src/conversation/get-catalog/`, `src/conversation/infrastructure/system-prompt.ts` (`contextBlock`)
- `services/assistant/migrations/0013_selection_starters.sql` (how starters for a selection kind are seeded), `apps/web/src/services/assistant/assistant.contract.ts` (the web side of the same contract)

## Requirement

The Assistant accepts a new selection kind, `attention-row`: one row of Needs you. Its `id` is the row id, its `label` the row title, its `excerpt` one line with the kind label, the context text, the action label and the path the action opens. A turn sent with it tells the model which row the person is asking about, with those facts, so "Why?" needs no retyping. The catalog answers three starters for this kind on the page kind `home`, the same for every row: "What is this?", "Why does it need me?", "What can I do about it?" (policy answers, viewer and editor). The web contract type lists the new kind.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `GET /catalog?page=home&selection=attention-row` answers 200 and its starters are exactly "What is this?", "Why does it need me?", "What can I do about it?" in that order.
2. `GET /catalog?page=home` (no selection) does not list those three as starters.
3. A turn whose context carries an `attention-row` selection is accepted (no validation error) and the context given to the model names the row title and its excerpt.
4. A turn with an unknown selection kind is still refused as before.

## Constraints

- A new numbered migration; never edit an applied one. Everything stored is wiped on deploy, so no backfill.
- The same starters for every row kind (briefing decision 4): no per-kind branch.
- The context states facts about the row; it adds no instruction on how to answer.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Plan, source (never feed), Organization.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The web buttons (ticket 02).
- Home commands for the slash menu (`03-home-commands-and-re-run/01`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter ./services/assistant check` and `pnpm --filter ./services/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
