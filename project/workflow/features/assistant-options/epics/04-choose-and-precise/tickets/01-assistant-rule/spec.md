# Ticket 01 · The Assistant's rule: open gets options, precise is done as asked

Feature: `assistant-options` · Epic: `04-choose-and-precise` · Size: M · Depends on: `02-offer-and-wait/02-answer-the-offer`, `03-options-in-the-page/03-panel-and-composer`

## Read first

- `AGENTS.md` (rules 1, 9, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/brief.md` (decisions 1, 3, 4, 6, 10, 14)
- `services/assistant/.agent/README.md`, `.agent/agents/assistant.md` ("Analyses", "The Plan rule", "Asking the person")
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md`, `page-craft/SKILL.md`, `tool-choice/SKILL.md`
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`, `strands-assistant-harness.spec.ts` (`ScriptedModel`), `turn-toolbox.spec.ts`
- `services/assistant/README.md` (what epic 02 wrote about `offer_options`)
- `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` (point 7)

## Requirement

The Assistant's knowledge files carry the rule, and checks guard it. What the Assistant does in each case is its judgement; this ticket gives it the facts, the tool and the limits, not a script per request.

In the knowledge files (Markdown only, where analyses and their changes are described):
- A request about the analysis on the right that is open to interpretation gets options with `offer_options`; a precise request is done as asked and never gets options.
- Options are 2 to 6 ways to show it, each one block written with the calculations the analysis already has; when what is asked needs a calculation the analysis lacks, options are not offered.
- The place (`after`) is where the result would go in the page.
- The answer that offers gives its conclusion first and says in one sentence that the options are in the analysis and that the person chooses.
- Offering writes nothing. After the answer: what was chosen, and only that, is added at the offered place in one change with one `change` sentence; a cancelled offer adds nothing; an answer in words is read against the options offered.
- A version changes when the page or a calculation changes, never with data.

Checks:
- The knowledge-files spec asserts the rule is present: the open and the precise case, "never" for options on a precise request, only existing calculations, nothing written before the choice, only what was chosen is added.
- A scripted-model test: an offer answered with `chosen` leads to a write of the page that carries the same turn id as the offer; an offer answered with `cancelled` leads to no write.
- An ADR in `docs/decisions/` (next free number) records the contract: offering options as a kind of wait of the turn (amending 0018), options checked like a revision, drawn inside the page frame, and the rule that offering makes no version.

## Acceptance

Observable statements; the validator checks them from the outside.

1. The knowledge-files spec has assertions for each of the six points and passes.
2. The scripted-model test for `chosen` and for `cancelled` passes.
3. Given an analysis open, when the person asks openly how to show what the analysis has, then options are offered and the version does not change until they add.
4. Given the same, when the person asks for one named chart of named things, then no options are offered and the next version has it.
5. Given options chosen, then the next version has exactly those and its sentence says what was added.
6. The new ADR exists and `docs/decisions/0018-*.md` points to it.

## Constraints

- No prompt text in TypeScript.
- Do not script the Assistant per scenario or add example dialogues that fix its words; state rules and limits.
- The line limits the knowledge-files spec enforces stay respected.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Changing when the Assistant asks a question or makes a Plan.
- Options for filters or sections (`assistant-options-non-chart`).
- A live-model evaluation harness.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
