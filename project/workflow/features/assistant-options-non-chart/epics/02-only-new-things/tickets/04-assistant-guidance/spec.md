# Ticket 04 · The Assistant is told to offer only what the page does not have

Feature: `assistant-options-non-chart` · Epic: `02-only-new-things` · Size: S · Depends on: `02-only-new-things/01-offer-only-new`

## Read first

- `AGENTS.md` (rules 1, 2, 9, 20)
- `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options-non-chart/brief.md` (decisions 1, 2, 8)
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md` (the lines on `offer_options`), `services/assistant/.agent/agents/assistant.md`
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`
- `git show c28ef34a 71cb5cef f55ece01` in the worktree: the guidance as it was written for the first build

## Requirement

What the Assistant reads about choices says, in the plain and general way the file already uses (facts and rules, never a script for one request):

- An option stands for something the page does not have. Before offering on a request about the open analysis, the page is read, so that nothing already on it is offered as an option.
- What the page already has may be said in the answer in the Assistant's own words; it is never an option.
- Taking something off the page, like any named change, is a precise request: it is done as asked, as one version, with no options.
- The lines about `onPage`, about what arrives ticked, and about a result that names what stays, what is new and what leaves are gone.
- What stays: an open request gets more than one option (2 to 6); an option stands for any change of the page, drawn when there is something to draw and `drawn: false` with no `source` when there is not; the line of an option says a fact read from the person's data in this turn; after a choice, one edit and one version.
- The knowledge test follows the text: it no longer expects `onPage`, and it expects the rule that options are only what the page does not have.

## Acceptance

Observable statements; the validator checks them from the outside.

1. `analysis-page/SKILL.md` has no `onPage`, no "arrives ticked", no "stays" and "leaves" as lists of a result; it says options are for what the page does not have and that taking something off is done as asked.
2. The service's tests are green.
3. In the running product, on an analysis that has a sentence, a table and a gender choice: "What else could this page explain? Let me choose, by name only, nothing drawn" and "I want to be able to filter this" each give options none of which is ticked and none of which stands for the sentence, the table or the gender choice.
4. In the running product, "Take the gender choice off the page" gives no options and a Version 2 without the gender choice.

## Constraints

- Vocabulary of AGENTS.md rule 9 (Assistant, Conversation; never "chat").
- Guidance gives tools, data and context; it does not script the Assistant's answer for a scenario, name the validation's sentences or fix where on the page a change goes.
- Write for the reader's first reading; no rule is said twice.
- Follow the existing structure of the file; do not introduce a new pattern without stating it in the report.

## Out of scope

- The tool, its schema and its result (ticket 01).
- Where a control added by a choice lands and which figures follow it (pending row raised by epic 01).

## Definition of done

- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No TODOs, no leftover mention of the removed idea.
- Nothing committed; the report lists the files touched.
