# Ticket 03 · The web no longer carries or ticks an option on the page

Feature: `assistant-options-non-chart` · Epic: `02-only-new-things` · Size: S · Depends on: `02-only-new-things/01-offer-only-new`, `02-only-new-things/02-ui-plain-block`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` (decisions 1, 3; "The contract of a choice, as this feature leaves it")
- `apps/web/src/services/assistant/assistant.contract.ts`, `src/artifact-frame/messages.ts`, `src/artifact-frame/frame/offer-block.tsx`, `src/stores/assistant.offer.ts` and their tests (`messages.test.ts`, `frame/offer.test.tsx`, `stores/assistant.offer.test.ts`)
- `git show 6ff99b22` in the worktree: the commit that brought in what this ticket takes out (`git show ac270199` is the part that stays)

## Requirement

The web shows a choice exactly as it is offered, with no option marked as on the page.

- The type of an offered option in the web's contract and in the messages to the frame has no `onPage`; a message is read and passed on without it.
- The store of a waiting choice starts with the ticks the service gives (none for a new wait) and adds none of its own, on arrival, after a reload and after more options.
- The frame gives the block the options with their name, line, drawing when they have one, and reason when not possible; nothing else.
- What stays from this feature: an option with no `source` is shown with no drawing and is not checked as a drawing.
- Tests of the removed behaviour are removed; tests of the option with nothing to draw stay green.

## Acceptance

Observable statements; the validator checks them from the outside.

1. No file under `apps/web/src/services/assistant`, `apps/web/src/artifact-frame` or `apps/web/src/stores/assistant.offer*` has `onPage`.
2. The workspace's check and tests are green.
3. In the running product, options with nothing drawn arrive with nothing ticked, stay so after a reload, and adding one makes Version 2.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat").
- The product never knows what is being chosen: no code, test name, type or text says "filter" or "control".
- Other files of `apps/web` use the word `onPage` for unrelated things (documents, conversations, playbooks): they are not touched.
- Take out, do not disable: no flag, no optional leftover field.
- `packages/ui` is consumed from its build: run `pnpm --filter @helios/ui build` before the web's check.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `packages/ui` and `services/assistant` (tickets 01, 02 and 04).

## Definition of done

- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
