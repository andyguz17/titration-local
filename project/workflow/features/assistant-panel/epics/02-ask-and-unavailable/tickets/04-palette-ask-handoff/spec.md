# Ticket 04 · Palette Ask hand-off

Feature: `assistant-panel` · Epic: `02-ask-and-unavailable` · Size: S · Depends on: `02-ask-and-unavailable/02-composer-and-context-chip`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/assistant-panel/brief.md` (decision 1)
- `docs/design/modules/00-shell/brief.md` (the palette's Ask row)
- `AGENTS.md` (rules 1, 2, 9, 13)
- `.agents/skills/ui/SKILL.md`
- `apps/web/src/shell/Palette.tsx` (Ask row), `apps/web/src/stores/palette.ts` (`ask`, `lastAsk`), `apps/web/src/stores/palette.test.ts`, `apps/web/src/shell/Palette.test.tsx`
- `apps/web/src/stores/assistant.ts` (`newConversation`, `ask`)

## Requirement

Choosing the palette's Ask row with typed text closes the palette, opens the dock, starts a new conversation with the current page as origin and asks the text through the assistant store, so the person sees the question as the first turn with the unavailable explanation. With empty text the behaviour of ticket 01-02 stands (the dock opens on the list). `lastAsk` in the palette store is removed if nothing else reads it (rule 2: check every consumer first); otherwise keep it and say why in the report.

## Acceptance

1. Ctrl+K, typing "Which sources stopped receiving?" and choosing the Ask row: the palette closes, the dock is open, a new tab "Which sources stopped receiving?" is active with that question as its first turn and the unavailable sentence under it.
2. Doing it again with another text creates a second conversation; the first is untouched.
3. Empty text still opens the dock on the list without creating a conversation.
4. The palette and store tests are updated and pass.

## Constraints

- The palette calls the stores; it never calls the service (ADR 0013).
- Vocabulary (rule 9).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing what the topbar Ask field does; slash commands in the palette.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- No logs (no protected health information, no secrets).
- Nothing committed; the report lists the files touched.
