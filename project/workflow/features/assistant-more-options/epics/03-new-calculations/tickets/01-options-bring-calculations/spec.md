# Ticket 01 · Options bring their own calculations

Feature: `assistant-more-options` · Epic: `03-new-calculations` · Size: L · Depends on: `02-ask-for-more/01-more-in-the-same-choice`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/modules/02-analysis/assistant-more-options/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/brief.md` (decisions table and "The contract of a choice")
- `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md`, `docs/decisions/0018-assistant-contract.md`
- `services/assistant/README.md` ("Offer options"), `services/assistant/src/conversation/tools/README.md`
- `services/assistant/src/conversation/tools/offer-options.ts`, `infrastructure/offer-check.ts` (`missingCalculations`) and their specs
- how a calculation of an analysis is defined, run and read by the page today: start from `services/assistant/.agent/skills/product/analysis-page/SKILL.md` and find every caller (rule 2)
- `apps/web/src/artifact-frame/frame/offer-block.tsx`, `offer-source.ts` (how an option is drawn in the frame)
- `docs/design/05-pending.md` row 325 (closed by this feature)

## Requirement

Use case: offer options with calculations. An option may carry, beside what it draws, the calculations it needs that the analysis does not have. They are calculations of the same kind the analysis uses (SQL over the views of the Organization), with names that do not collide with the analysis's own.

- Before the person sees an option, its calculations run against the person's data and the option is drawn with the result, on the server's page check and then in the frame. An option is never drawn from numbers written by the Assistant.
- An option whose calculation fails to run or cannot be drawn is not shown; the failure goes back to the Assistant as the check does today, so it can correct it.
- Nothing of an offered option is kept in the analysis: its version, its Source and its calculations are the same until the person adds (ticket 02).
- The web receives what it needs to draw the option with those results and nothing else.
- Applies to the first set and to later sets.
- The Assistant's instructions say that an option may bring calculations and when (the request needs something the analysis lacks). ADR 0045 gains the amendment; `services/assistant/README.md` follows.

## Acceptance

Observable statements; the validator checks them from the outside.

1. With an analysis that has no calculation by decade of birth, a request for more "by decade of birth" ends with options whose drawings show decades with numbers from the data.
2. While those options wait, the analysis is at the same version and its Source has no new calculation.
3. An offered option whose calculation fails is not in the set the person receives.
4. The same organization scoping and limits that apply to a calculation of the analysis apply to a calculation of an option.
5. Unit tests cover: an option with a calculation that runs; one that fails and is sent back; a name that collides with a calculation of the analysis is refused.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat"); every text the person reads is in plain words.
- Rule 11: the run of a calculation goes through the path the analysis already uses (web to titration to HFS; never the web to HFS).
- Rule 12: log calculation names, ids and durations; never rows or values.
- No cap on rows invented here; use the limits the analysis's calculations already have.
- Row 325's rule stays for the version: a version changes with the page or a calculation of the analysis, never with data and never with an offer.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Keeping calculations on add (ticket 02).
- Deciding that the data cannot support an option (epic 04).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.

## Constraints added by the council (2026-12-14)

Verdict: `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/council/2026-12-14-option-calculations.md`. It widens this ticket to `services/titration` and `apps/web`; ADR 0045's "`services/titration` is not touched" is amended here, `services/mcp` stays untouched.

- The Assistant service runs each option calculation before the page check, with the turn's identity (as the page renderer calls Titration), through one new Titration command and endpoint beside `RequestCalculation`: same review, same queue, same Organization scoping and limits. It waits for the runs before taking a renderer slot and reads only id, status, reason and details, never rows.
- Option calculations are SQL without parameters.
- Offered request rows in `analysis_calculation_requests` carry a marker and a hash of the code in their dedupe key (a new migration; the foreign key to a kept calculation is relaxed for offered rows only; the cascade from the analysis and the per-analysis limits stay). Every reader that takes the newest request per name (`NpgsqlPlaybookDraftReader.SelectPieces`, `Current`, `StoredPageAnalysis`) skips offered rows, so an offer never blocks Publish and never enters a version.
- Inside one choice, one name with the same code shares one run; one name with two different codes is refused to the Assistant; a name of the analysis is refused (as the spec says).
- The offer carries `{name, requestId}` per option calculation, nothing else of it reaches the web (no SQL). The page check and the frame answer those names by reading `calculation-results?ids=`; the web store keeps the known id instead of posting a request. `page-check-requests.ts` gains no new path.
- No MCP tool is added.
- Rows of options not chosen are removed when the choice ends: that part belongs to ticket 02 of this epic.
- ADR 0045 gains the amendment (this decision), ADR 0035 points 4 and 6 a line that names the offered request; the OpenAPI of Titration is regenerated; definition of done now also covers `services/titration` tests and checks and the web's.
