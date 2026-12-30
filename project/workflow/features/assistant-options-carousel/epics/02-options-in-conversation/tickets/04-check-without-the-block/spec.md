# Ticket 04 · The check of an offer with no block in the page

Feature: `assistant-options-carousel` · Epic: `02-options-in-conversation` · Size: L · Depends on: `02-options-in-conversation/03-block-out-of-the-analysis`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20, 21)
- `docs/modules/02-analysis/assistant-options-carousel/brief.md` (the decided behaviour; every text the product draws is under Behaviour)
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-carousel/brief.md` (decisions table)
- `.agents/skills/backend/SKILL.md`, `.agents/skills/ui/SKILL.md`, `services/assistant/README.md`
- `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md`, `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `services/assistant/src/conversation/infrastructure/offer-check.ts` and its spec, `offer-repeats.ts`, `titration-option-calculations.ts`
- `services/assistant/src/conversation/tools/offer-options.ts` (the schema, `after`, the description) and its spec
- `apps/web/src/page-check/CheckFrames.tsx` and its test, `apps/web/src/pages/conversation/checkAnalysisPage.ts`, `apps/web/src/stores/check-runs.ts`, `apps/web/src/artifact-frame/frame/offer-measure.ts`, `apps/web/frame-test/page-check*.spec.ts`
- `services/assistant/.agent/agents/assistant.md`, `.agent/skills/product/analysis-options/SKILL.md`, `.agent/skills/product/analysis-page/SKILL.md`

## Requirement

Every option is still checked before the person sees it, as every revision of a page is; the check no longer depends on a block drawn inside the page.

- **What is checked.** Each option is drawn alone, as the person will see it in the box, and must draw: no error, something visible, and whatever the check asks of a drawing today that still has a meaning for an option drawn alone. What only had a meaning for the block in the page (where the block sat, how the grid measured) is removed with its messages and tests.
- **The place.** The Assistant still names the place of the page where the chosen options will go; it is where they are added and where the full size is shown. A place the page does not have, or has more than once, is the end of the page (ADR 0045, amendment of 2026-12-16, point 6); it does not refuse the offer.
- **Repeats, ids, calculations, options that are not possible**: unchanged.
- **What the Assistant is told.** The description of the tool and the Assistant's guidance say where the person sees the options and chooses: in the conversation, in a box, one option large and all of them small, with a way to see each at full size in the place of the analysis where it would go. Written as what is true now, with no word on what it used to be. The guidance gives no script: when to offer options and what to say stay the Assistant's judgement.
- ADR 0045 is amended in place with a dated section for this change.

## Acceptance

Observable statements; the validator checks them from the outside.

1. An offer whose option throws when drawn is refused before the person sees it, and the Assistant is told which option and why (covered by a spec of the service and a test of the web check).
2. An offer whose place is not in the page, or is there twice, is shown and its place is the end of the page (spec, as today).
3. A valid offer reaches the person: after an open request the box shows options with drawings.
4. The description of `offer_options` and the Assistant's guidance do not say the options are shown inside the analysis.
5. `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md` has a section dated 2026-12-21 or later that says the options are shown in the conversation.

## Constraints

- The place rule is ADR 0045, amendment of 2026-12-16, point 6: a place that does not serve is the end of the page and never refuses the offer. `isOnePlace` and its spec in `offer-check.spec.ts` stay as they are; this ticket does not change the rule.

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"). Every text the person reads is the one the feature brief gives, word for word.
- The boards are followed strictly for layout, controls, states and the texts the product draws; the drawings, the names of the options and the Assistant's sentences on them are examples (rule 21). Never style, force or test the inside of a drawing.
- No test of looks: no assertion on colours, borders, shadows or class names.
- No mocked data, no examples and no magic strings in product code; reuse what exists.
- No timer or threshold to hide a loader.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.
- The Assistant is told what is true, never what it cannot do or what used to exist.
- A test of the Assistant depends on structure (a tool call, a typed field), never on its prose.

## Out of scope

- How a request for more options travels (epic 04).
- The Assistant's judgement of when to offer options.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
