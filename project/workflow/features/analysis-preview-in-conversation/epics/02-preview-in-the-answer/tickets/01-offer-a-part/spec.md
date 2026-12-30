# Ticket 01 · The Assistant offers a part with its answer

Feature: `analysis-preview-in-conversation` · Epic: `02-preview-in-the-answer` · Size: L · Depends on: none

## Read first

- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 13, 20)
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-preview-in-conversation/brief.md`: "Decisions from the briefing" and "Settled by logic"; they win over the three repo briefs
- `.agents/skills/backend/SKILL.md`
- `docs/modules/02-analysis/analysis-preview-in-conversation/brief.md`, "Contracts and data"
- `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md` (the offered calculations and what settling removes), `0042-page-check-on-the-server-and-pages-drawn-freely.md`, `0018-assistant-contract.md`
- `services/assistant/src/conversation/tools/` (`README.md`, `offer-options.ts`, `where-i-looked.ts`), `offer-check.ts`, `send-turn/turn-recorder.ts`, `assistant-event.ts`, `services/assistant/migrations/`
- `services/assistant/.agent/skills/`: `product/tool-choice`, `product/analysis-page`, `pages/page-conversation`
- `services/titration/Titration.Application/Analyses/` (`RequestOfferedCalculation`, `SettleOfferedCalculations`), `services/titration/Titration.Domain/Analyses/Pages/PageBlock.cs`

## Requirement

The Assistant can offer a part of an analysis with its answer. Use case `OfferPreview`, local tool `offer_preview`.

- **Input**: the kind (`table`, `number`, `chart`), the name, the source of one first-level part of the page with its id and title, and the calculations it needs that the analysis lacks (`{name, sql}`, as an option brings them).
- **It does not wait**: the turn goes on. The Assistant may offer more than one in an answer.
- **Where it goes**: the preview belongs after the sentence that introduces it. The stored turn and the stream keep its place in the answer, so it is drawn there live and when reopened.
- **Check**: as an option, it runs its calculations and is drawn by the page check before the person sees it. One that does not pass is refused to the Assistant with the reason, and nothing is shown or stored.
- **Kept with the turn**: id, kind, name, source, the calculations as `{name, requestId}` without SQL for the web, its place, and its state: `waiting`, `discarded` or `added` with the version. A preview event carries it in the stream, and `GET /conversations/{id}` returns it in its turn as `previews`.
- **Its data lasts**: the offered calculations of a preview belong to it. Choosing or cancelling options, or another preview, does not remove them. They stay while it waits and are removed when it is discarded. Their SQL stays on the server, so it can become a calculation of the analysis when the preview is added.
- **Only with an analysis**: the tool exists only when the turn has an analysis of the conversation open.
- **Nothing else changes**: no page, no calculation of the analysis, no version, no Library entry.
- **Knowledge**: the files above say what a preview is for, beside options and direct changes: a question about the data gets its answer and, when part of it is worth keeping, a preview; an open request to change the analysis gets options; a precise request is done as asked. Written as what each tool is for, not as a script per question, and with nothing about how it used to be.
- **Decision record**: a new ADR (the next number) says that a preview is kept with its turn, owns its calculations and is never a version, and it amends the settling of ADR 0045.

## Acceptance

1. With an analysis open, an answer that offers a table returns, in `GET /conversations/{id}`, a turn with one entry in `previews`: kind `table`, a name, state `waiting`.
2. The analysis keeps its versions: the list is the same before and after.
3. No SQL is in the conversation the web reads.
4. A preview whose part does not draw, or whose calculation fails, is refused to the Assistant with the reason and is not stored.
5. Choosing or cancelling options on the same analysis leaves the data of a waiting preview readable.
6. With no analysis open the tool is not among the tools of the turn.

## Constraints

- Same review of SQL, queue, limits and Organization scoping as an offered calculation.
- `services/mcp` is not touched.
- Vocabulary of AGENTS.md rule 9; product copy exactly as written here.
- Logs carry ids, never a row of data, the text of a person or SQL with values.
- Follow the existing structure of the workspace; a new pattern or dependency is stated in the report.

## Out of scope

- Drawing the box
- Adding the part
- A fixed number of previews per answer

## Definition of done

- Tests for the rules of this ticket pass and the existing ones still pass. No test of looks: no colours, borders, shadows or CSS classes.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- The build and the tests of `services/titration` are green, with the commands of its README; `services/titration/openapi/titration.json` and its consumers are regenerated when a route changes.
- No mocked data, no example in product code, no dead code, no TODOs.
- Nothing committed; the report lists the files touched.
