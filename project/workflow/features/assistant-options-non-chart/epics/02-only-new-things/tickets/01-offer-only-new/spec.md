# Ticket 01 · The offer no longer knows an option on the page

Feature: `assistant-options-non-chart` · Epic: `02-only-new-things` · Size: M · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 13, 20)
- `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`, `services/assistant/src/conversation/tools/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` (decisions 1 to 3; "The contract of a choice, as this feature leaves it")
- `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md` (the two amendments of 2026-12-15)
- `services/assistant/src/conversation/tools/offer-options.ts`, `send-turn/turn-recorder.ts`, `resume-turn/resume-turn.request.ts`, `resume-turn/resume-turn.handler.ts` and their specs; `infrastructure/offer-check.spec.ts`
- `git show dc706102` in the worktree: the commit that brought in what this ticket takes out

## Requirement

The Assistant service has no option that stands for something the page has.

- The input of `offer_options` has no `onPage`. An option is drawn (`source`), not drawn (`drawn: false`) or not possible, as the first amendment of 2026-12-15 says.
- A new wait starts with nothing chosen; a request for more adds no ticks of its own.
- The result the Assistant reads after a choice is the one of before the second amendment for every choice: each chosen option with id and name, and `source` only when drawn. There is no `stays`, `added` or `leaves`, and no note about them.
- The number of ids a choice accepts goes back to what it was before `onPage` if that limit was raised only for it; if another behaviour of today needs the raised limit, it stays and the report says which.
- What is stored on the waiting turn and sent to the web carries no `onPage`.
- ADR 0045: the amendment "an option may stand for what the page has today" is replaced by a short amendment dated 2026-12-15 that says it was withdrawn the same day and why (owner: options are only new things; taking something off the page is a precise request). The first amendment stays.
- Tests that covered the removed behaviour are removed; tests of the option that is not drawn stay green.

## Acceptance

Observable statements; the validator checks them from the outside.

1. No file under `services/assistant/src/conversation/tools`, `send-turn` or `resume-turn` has `onPage`, `isOnPage` or `onPageIdsOf`, and `offer-options.ts` has no `stays` and no `leaves` as fields of a result.
2. The service's checks and tests are green.
3. An offer of options that are not drawn is still accepted (the specs of the first amendment pass).
4. ADR 0045 says the second amendment is withdrawn and no longer describes `onPage` as current.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat").
- No mocked data, no example values and no compared or sent magic strings in product code.
- Take out, do not disable: no flag, no optional leftover field, no compatibility path (nothing stored is kept across a deploy).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The guidance the Assistant reads (`.agent/skills/product/analysis-page/SKILL.md`) and `infrastructure/agent-knowledge-files.spec.ts`: ticket 04.
- `apps/web` and `packages/ui`: tickets 02 and 03.

## Definition of done

- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green, except tests of `agent-knowledge-files.spec.ts` that assert the guidance ticket 04 rewrites: name them in the report.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
