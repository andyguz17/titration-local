# Ticket 03 · Each option is checked before it is offered

Feature: `assistant-options` · Epic: `02-offer-and-wait` · Size: M · Depends on: `02-offer-and-wait/01-offer-options-tool`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/brief.md` (decisions 1, 4, 8, 9, 10)
- `services/assistant/README.md` (Send a turn, Client tools, Confirmations, Questions, Turn, Database)
- `services/assistant/src/conversation/tools/README.md`, `tools/index.ts`, `tools/ask-person.ts`, `tools/ask-person.spec.ts`
- `docs/decisions/0018-*.md` (the amendments on pause and resume and on questions), `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md`
- `services/assistant/src/conversation/infrastructure/page-check.ts`, `page-check.spec.ts`, `services/assistant/src/page-renderer/`
- `docs/decisions/0042-page-check-on-the-server-and-pages-drawn-freely.md`
- `packages/ui/src/page/page-scope.ts`, `packages/ui/schemas/page-scope.v1.json`
- `apps/web/src/page-check/` (the frame the server check draws with)

## Requirement

Use case: Check an offer. Before `offer_options` stops the turn, every option is checked the way a revision of a page is checked before the person sees it.

- An option's source must be one block of a page: it parses, uses only what the page scope allows, and names in `useCalculation` only calculations the analysis has at its latest version.
- Each option is drawn by the server's page check with the analysis's calculations and must draw without error and with something visible, by the same verdict rules a page revision is judged with.
- `after`, when not null, must name a block of the latest version of the page.
- When every option passes, the offer proceeds as ticket 01 says. When any fails, the tool does not stop the turn: it returns to the Assistant a result that says the offer was not made and lists, per option id, the problem in the words the page check uses for a page. Nothing is streamed to the person, nothing is stored as waiting. The Assistant may correct and call again in the same turn.
- The check never writes to Titration: no page, no calculation, no version.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given an offer where one option names a calculation the analysis does not have, then the result says the offer was not made and names that option id and the missing calculation; the turn is not `waiting`.
2. Given an offer where one option's source does not parse or imports something outside the page scope, then the same, naming that option.
3. Given an offer whose `after` names no block of the page, then the offer is not made and the result says so.
4. Given an offer where every option draws, then the turn waits as in ticket 01.
5. Given any of the above, then the list of versions of the analysis is unchanged.
6. The service README says that options are checked before they are offered and what the Assistant gets back when one fails.

## Constraints

- Reuse the page check; do not build a second renderer or a second set of verdict rules.
- The check's time is logged with ids and counts only.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Letting an option bring a calculation of its own (pending row 325).
- Showing a failed option to the person as not possible (`assistant-more-options`).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
