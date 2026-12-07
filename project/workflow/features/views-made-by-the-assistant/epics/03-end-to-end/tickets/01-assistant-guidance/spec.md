# Ticket 01 · The Assistant knows the tools that look at the data and save a view

Feature: `views-made-by-the-assistant` · Epic: `03-end-to-end` · Size: M · Depends on: `01-data-shape/03-shape-tools`, `02-view-door/03-create-view-tool`

## Read first

- `AGENTS.md` (rules 2, 9, 11, 12, 13, 20)
- `docs/decisions/0037-views-made-by-the-assistant.md` (the decision this feature builds)
- `services/assistant/README.md` (how agent and skill files are loaded)
- `services/assistant/.agent/skills/product/tool-choice/SKILL.md` (lines on Views, HFS and "What changes data")
- `services/assistant/.agent/skills/product/analysis-page/SKILL.md` ("look at the data first")
- `services/assistant/.agent/agents/assistant.md` and `src/conversation/tool-metadata.ts` (fixed and deferred tools)
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` (what pins those files)

## Requirement

The Assistant's knowledge files say what the three new tools give it and where they sit among the data tools. They state facts and context, not a script: what `titration_get_data_shape` and `titration_get_resource_shape` answer; that an Organization can hold data and no views; that `titration_create_view` saves a view for the whole Organization, that such a view describes the structure of the data and follows the naming convention of the existing views, and that what narrows data to a question belongs in the calculation; that an existing view is preferred to a new one. The Assistant can reach the three tools in a turn.

## Acceptance

1. On a stack whose HFS holds the sample and no views, a new conversation asked "How many laboratory orders were placed per month?" ends with an answer that carries numbers; the answer does not say the Organization has no data and does not send the person to Data sources.
2. After that conversation `GET /analyses/views` lists at least one view, and every view it lists has a description on every column.
3. The three tools are in the tool lists the Assistant's tests pin, placed as the existing `titration_*` view tools are (fixed or found through search, whichever those are).
4. "What changes data" in `tool-choice` names `titration_create_view` as a write.

## Constraints

- Guidance gives tools, data and context; it does not prescribe what the Assistant says or a fixed sequence per scenario.
- Vocabulary of AGENTS.md rule 9; never "chat", "tenant", "mapping".
- No flag markers: the behaviour is on everywhere (briefing decision 2).
- The convention of views is linked or summarised from `packages/fhir-load/README.md`, section "The views", in the words the model needs; it is not duplicated at length.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Any change to the conversation's events or to what the page shows while a tool runs.
- A Plan or an approval step before creating a view (briefing decision 6).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with the Organization id and the ids of the flow; no protected health information, no value read from a resource, no secrets.
- Nothing committed; the report lists the files touched.
