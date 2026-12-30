# Ticket 02 · The block without the form for what is on the page

Feature: `assistant-options-non-chart` · Epic: `02-only-new-things` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` (decisions 3 to 6)
- `packages/ui/src/components/options/options-offer.tsx`, `option-choice.tsx`, `options-pages.tsx`, `options-offer.stories.tsx`, `options-offer.test.tsx`
- `git show 1fe78e9b` in the worktree: the commit that brought in what this ticket takes out (`git show 5e15c6bd` is the part that stays)

## Requirement

The block of options of `@helios/ui` has one form.

- An option cannot say it is on the page: the prop is gone from the option's type.
- The label always reads "The Assistant is waiting for your choice · not in the analysis yet".
- The line under a name is the one the option carries, with no prefix.
- The foot never counts what is on the page and never names what leaves. The buttons are always "Cancel", the middle one ("Add all" or "Add these …" as today) and "Add the N chosen" ("Add the chosen" with nothing ticked), enabled and disabled as before the removed form.
- The block starts with the ticks it is given and adds none of its own when a set arrives.
- What stays from this feature: an option with no drawing is as tall as its text; a choice where no option has a drawing shows no "Drawn with your data. Hover a chart to read its values." and its field reads "None of these? Say what you want instead"; with at least one drawing the texts are today's.
- Stories and tests of the removed form are removed; a story and tests of a choice with nothing drawn stay.

## Acceptance

Observable statements; the validator checks them from the outside.

1. No file under `packages/ui/src/components/options` has "On the page today", "New · " or "New · " as a prefix, "Use the", "leaves the page", "unchanged until you choose", or a prop of an option named `onPage`.
2. A choice of options with nothing drawn renders "Cancel", "Add all" and "Add the chosen", no "Drawn with your data. Hover a chart to read its values." and the field "None of these? Say what you want instead" (covered by a test).
3. The workspace's check and tests are green.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The product never knows what is being chosen: no code, test name, type or text says "filter" or "control".
- No mocked data, no example values and no compared or sent magic strings in product code.
- Take out, do not disable: no flag, no optional leftover prop.
- `OptionsDots` has a prop named `onPage` for changing the page of options: it is unrelated and stays.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- `apps/web` (ticket 03): after this ticket the web may not compile until ticket 03 is done; say so in the report and do not touch the web.

## Definition of done

- Tests for the kept behaviour pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
