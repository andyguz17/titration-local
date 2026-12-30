# Ticket 03 · The block out of the analysis

Feature: `assistant-options-carousel` · Epic: `02-options-in-conversation` · Size: M · Depends on: `02-options-in-conversation/02-box-in-conversation`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20, 21)
- `docs/modules/02-analysis/assistant-options-carousel/brief.md` (the decided behaviour; every text the product draws is under Behaviour)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-carousel/brief.md` (decisions table)
- `.agents/skills/ui/SKILL.md`, `apps/web/README.md`
- `.agents/skills/backend/SKILL.md` (the procedure of rule 2: every caller, consumer and test)
- `apps/web/src/artifact-frame/`: `frame/offer-block.tsx`, `frame/offer-source.ts`, `frame/offer-place.ts`, `frame/offer-measure.ts`, `frame/main.tsx`, `frame/page-view.tsx`, `frame/number-selection.ts`, `frame/preview-block.tsx`, `messages.ts`, `useArtifactFrameHost.ts`, `index.ts`
- `apps/web/src/pages/conversation/ShownPageFrame.tsx`, `AnalysisPageFrame.tsx`, `useWaitingOffer.ts`, `OfferNotSent.tsx`
- `apps/web/frame-test/offer.spec.ts`, `harness.tsx`
- `packages/ui/src/components/options/options-offer.tsx`, `options-pages.tsx`, their stories and tests, `packages/ui/src/index.ts`, `packages/ui/README.md`

## Requirement

Everything that drew the options inside the page of the analysis is removed, with its tests, in the same change (AGENTS.md rule 20: no path is kept for what nobody uses).

- The page of an analysis never draws a block of options: the slot, the holder, the report of its place, the scroll to it, and the messages between the app and the frame that carried an offer, its ticks, its answers and its place.
- What an option needs to be drawn alone, and what a preview at full size needs, stays and is shared: the code that runs one piece in the scope of the page, the boundary that catches what one piece throws, the place of a preview in the page.
- `@helios/ui` loses `OptionsOffer`, `OptionsDots` and `ChosenLine` with their stories and tests; the component table of its README follows.
- The frame tests of the block are replaced by frame tests of an option drawn alone.
- What measures an offer for the check before it is shown is not removed here when ticket 04 still needs it; say in the report what was left for ticket 04.

## Acceptance

Observable statements; the validator checks them from the outside.

1. With options waiting, the page of the analysis in the panel has no element `[data-slot=options-offer]` and no text "The Assistant is waiting for your choice".
2. `OptionsOffer`, `OptionsDots` and `ChosenLine` appear nowhere in `packages/ui/src` or `apps/web/src`.
3. No file of `packages/ui/src/components/options` contains `grid-cols-2`.
4. `pnpm --filter @helios/ui test`, `pnpm --filter @titration/web test` and both `check` are green.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"). Every text the person reads is the one the feature brief gives, word for word.
- The boards are followed strictly for layout, controls, states and the texts the product draws; the drawings, the names of the options and the Assistant's sentences on them are examples (rule 21). Never style, force or test the inside of a drawing.
- No test of looks: no assertion on colours, borders, shadows or class names.
- No mocked data, no examples and no magic strings in product code; reuse what exists.
- No timer or threshold to hide a loader.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The check of an offer before it is shown (ticket 04).
- The request for more options and its messages on the service (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
