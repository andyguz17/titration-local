# Ticket 04 · While the options are drawn, and when the request fails

Feature: `assistant-more-options` · Epic: `02-ask-for-more` · Size: S · Depends on: `02-ask-for-more/03-frame-and-store`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/ui/SKILL.md`
- `docs/modules/02-analysis/assistant-more-options/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/brief.md` (decisions table)
- `packages/ui/src/components/options/options-offer.tsx` and its stories and tests
- the loader the panel shows while a page is written (boards `Loader-Writing.dc.html`, `Loader-Running.dc.html`; find its component in `@helios/ui` through the ui skill)
- `apps/web/src/pages/conversation/OfferNotSent.tsx`, `apps/web/src/stores/assistant.ts` (`offerAnswers`: sending, not sent)
- `docs/design/05-pending.md` row 327

## Requirement

From the press of "More options" until the new set arrives, the block shows a new last page, its dot current, with the loader of the panel in the place of the options (the same component and motion; no new loader). Its accessible name is "Drawing more options". The line above the heading reads "Options N of N · you asked “the sentence”". Cancel, both add buttons, the field and "More options" are disabled; the dots work and earlier pages can be read, their tick boxes disabled until the set arrives.

- The set arrives: the loader's page becomes the set.
- The Assistant has nothing new: the loader's page and its dot go away, the block shows the page it showed before, everything is enabled.
- The request is not taken or fails: the same, and the line the product shows for an answer that was not sent appears as it does today for a choice.
- A story shows the page being drawn.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Right after pressing "More options" the block shows one dot more, the last one current, a loader with the accessible name "Drawing more options", and Cancel, the add buttons, the field and "More options" disabled.
2. While it is drawn, pressing the first dot shows the first options with their tick boxes disabled.
3. When the request fails the extra dot is gone, the earlier page shows, every control is enabled, the ticks are as before and the not-sent line shows.
4. The loader is the component the panel uses while a page is written; no new animation is added to `@helios/ui`.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- The loader must move (it does in the panel); reduced motion as that component already handles it.
- No copy other than the accessible name above.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- A new loader design (pending row 327).
- Retrying by itself.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
