# Ticket 02 · Answer the offer: chosen, cancelled or words

Feature: `assistant-options` · Epic: `02-offer-and-wait` · Size: M · Depends on: `02-offer-and-wait/01-offer-options-tool`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/brief.md` (decisions 1, 4, 8, 9, 10)
- `services/assistant/README.md` (Send a turn, Client tools, Confirmations, Questions, Turn, Database)
- `services/assistant/src/conversation/tools/README.md`, `tools/index.ts`, `tools/ask-person.ts`, `tools/ask-person.spec.ts`
- `docs/decisions/0018-*.md` (the amendments on pause and resume and on questions), `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md`
- `services/assistant/src/conversation/resume-turn/resume-turn.request.ts`, `resume-turn.handler.ts`, `resume-turn.handler.spec.ts`
- `services/assistant/src/conversation/send-turn/send-turn.handler.ts` (how typed words answer a waiting question), `confirmation-words.ts`
- `services/assistant/src/conversation/waiting-turn-closer.ts`, `infrastructure/waiting-state.ts`
- `services/titration/README.md` (Contract: one version per turn id)

## Requirement

Use case: Answer an offer. A turn that waits with an offer is resumed with the person's answer and the Assistant receives exactly it.

The offer, as it crosses workspaces (assistant service → web → page frame), has one shape everywhere:

- `analysisId`: the page analysis the options are for.
- `question`: the heading, 1 to 120 characters after trimming.
- `lede`: the line under it, 1 to 200 characters after trimming.
- `after`: the block of the page after which the options are shown and would be added, named the way the product already names a block of a page (the block reference that a version's `blocks` and the frame's single-block load use); `null` means the end of the page.
- `options`: 2 to 6 items, each `id` (unique in the offer), `name` (1 to 60 characters), `bestFor` (1 to 90 characters) and `source` (the JSX of one block of a page, written with the page kit and `useCalculation` over calculations the analysis already has).

The answer to an offer is one of: `{ kind: "chosen", ids: [...] }` with at least one id of the offer, `{ kind: "cancelled" }`, or words typed in the composer.

- Resume accepts, for a call id of kind `options`, the answer `chosen` or `cancelled`. Ids that are not in the offer, an empty list, or an answer of another kind (decision, question answer) are refused with the status the resume endpoint already uses for a wrong answer; the turn keeps waiting.
- The tool's result, as the Assistant reads it: for `chosen`, the options chosen, each with its id, name and source, in the order of the offer, and the place (`after`); for `cancelled`, that the person chose none and that nothing is to be added.
- Words typed in the composer while the offer waits are the answer, the way typed words answer a waiting question today: the turn resumes and the tool's result carries the person's words together with the list of options offered, so the Assistant can tell which they meant.
- The resumed turn is the same turn: everything it writes afterwards carries the same turn id, so Titration keeps it as one version.
- The turn's step for the offer records the answer for the conversation: the names chosen in the order of the offer, "Cancel", or the words typed. It is returned by the read of the conversation the way a question's answer is.
- Stop, and a turn abandoned by the existing rules, close the offer as they close a waiting question.

## Acceptance

Observable statements; the validator checks them from the outside.

1. Given a turn waiting with options a, b, c, when it is resumed with `chosen` [c, a], then the tool result lists a then c with their sources and the turn continues with the same turn id.
2. Given the same, when resumed with `cancelled`, then the tool result says none was chosen, and the step's recorded answer is "Cancel".
3. Given the same, when resumed with `chosen` [x] where x is not offered, or with an empty list, then the request is refused and the turn is still `waiting` with the same offer.
4. Given the same, when the person sends the message "the second one", then the turn resumes, the tool result carries those words and the offered options, and the step's recorded answer is "the second one".
5. Given a turn resumed with `chosen`, when the conversation is read, then the step of the offer carries the chosen names.
6. The service README documents the answer shapes and the recorded answer.

## Constraints

- One handler per use case; validation at the edge.
- Logs carry ids and the count chosen, never names, sources or the person's words.
- The answer shapes of confirmation, question and client tool are unchanged.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Writing the analysis (the Assistant does it with the tools that exist; rule in ticket `04-choose-and-precise/01`).
- Anything in `apps/web`.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
