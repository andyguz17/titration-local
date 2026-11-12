# Ticket 04 · The note under the starters title

Feature: `home-assistant-actions` · Epic: `02-ask-from-home` · Size: S · Depends on: none

## Read first

- `docs/modules/01-home/home-assistant-actions/brief.md` (feature brief) read with `/home/andres/Helios/titration/.claude/workflow/features/home-assistant-actions/brief.md` (decisions that replace its stale parts)
- `AGENTS.md` (rules 1, 2, 9, 10, 13)
- `.agents/skills/ui/SKILL.md`
- `docs/decisions/0020-*` (one Plan, confirmed once in the Conversation), `docs/design/05-pending.md` rows 13 and 114
- `apps/web/src/shell/AssistantConversation.tsx` (`STARTERS_NOTE`), `apps/web/src/shell/AssistantStarters.test.tsx`
- `packages/ui/src/components/assistant-panel/assistant-turn.tsx` (line near 142), `packages/ui/src/components/slash-menu/slash-menu.fixture.tsx`, `slash-menu.stories.tsx` (the same idea in other wording)

## Requirement

The note under "Ask about this page" reads "Answers stay here. Changes wait for your approval in this Conversation." on every page. The fixtures, stories and default texts of `@helios/ui` that still say changes appear in the page as proposals say the same thing in their own sentence. The selection note "Answers stay here." is unchanged.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Opening the Conversation from a page head shows the note `Answers stay here. Changes wait for your approval in this Conversation.`.
2. No file under `apps/web/src` or `packages/ui/src` contains "appear in the page as proposals" or "comes back as a proposal".
3. Opening the Conversation from a selection still shows `Answers stay here.`.

## Constraints

- Copy only: no behaviour, no layout.
- `apps/mvp` and the mockup generators are not touched here.
- Vocabulary of AGENTS.md rule 9: Assistant, Conversation, Plan, source (never feed), Organization.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The slash menu group label "Proposes in the page".
- Shell artboards and brief (the analyst folds the Home ones on this branch; the Shell wording stays with pending rows 13 and 114).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web test`, `pnpm --filter ./packages/ui check` and `pnpm --filter ./packages/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
