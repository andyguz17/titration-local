# Ticket 01 · A Plan step may be a section

Feature: `report-assistant` · Epic: `03-assistant-writes-under-a-plan` · Size: M · Depends on: `02-assistant-knows-the-report/02-report-pages-and-context`

## Read first

- `docs/modules/03-report/report-assistant/brief.md` (the feature brief; its decisions bind this ticket)
- `AGENTS.md` (rules 1, 2, 9, 10, 11, 12, 15)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0018-*.md` (the Plan amendment: 1 to 8 steps, `plan.step`, stopped reasons, continue), `docs/decisions/0020-*.md` (D1), pending rows 123, 124, 146 and 160 in `docs/design/05-pending.md`
- `services/assistant/README.md` (the Plan, confirmation and continue contract)
- `services/assistant/src/conversation/plan.ts` (`PLAN_STEP_KINDS`), `tools/confirm-plan.ts`, `tools/plan-step.ts`, `tools/accepted-plan.ts`, `step-done.ts`, `tools/step-runs.ts`, `infrastructure/data-profile-first.ts`, `infrastructure/new-analysis-plan.ts`
- `apps/web/src/stores/assistant.plan.ts`, `apps/web/src/shell/AssistantPlanSteps.tsx`, `AssistantConfirmation.tsx`, `packages/ui/src/components/plan/plan.tsx`
- Tests: `services/assistant/src/conversation/plan.spec.ts`, `tools/plan-step.spec.ts`, `test/conversation.e2e-spec.ts`; `apps/web/src/stores/assistant.plan.test.ts`, `apps/web/src/shell/AssistantConfirmation.test.tsx`

## Requirement

The Plan of the Assistant, built for Analysis, also serves a report. A step may be of the kind `section`: it names the section of the report it writes (its id and its number), and the Plan card shows "Section N" at the right of the step, where an Analysis step shows "Block N"; pressing it selects that section. A `section` step is done when the Assistant says so: it has no block to run. The rule that refuses a Plan until the data profile was read applies only to a Plan that has steps which build analysis blocks (query, compute, chart, measure); a Plan made only of section, commentary and other steps is not refused. Every other Plan rule is unchanged: 1 to 8 steps, nothing happens before Approve plan, the composer's Stop, "Stopped after step N of M" with Continue, nothing undone. A Plan with a name line stays what New analysis uses; a report Plan carries no name line.

## Acceptance

Observable statements; the validator checks them from the outside.

1. A Plan whose steps are all of kind `section` is accepted by `confirm_plan` without the data profile having been read; a Plan with a query step is still refused until it was.
2. Marking a `section` step done needs no run; marking a query, compute, chart or measure step done still needs its run, as before.
3. The `plan.step` events of a `section` step carry the section it names; the stored turn keeps it; the card shows "Section N" and pressing it selects the section in the Editor.
4. A Plan with nine steps is still refused; Stop, the stopped reasons and Continue behave for a section Plan as for an analysis Plan.
5. The Plan part of `services/assistant/README.md` lists `section` among the step kinds, and ADR 0018 gains a dated amendment line saying the same.

## Constraints

- Extend the one Plan mechanism; no second gate, no Report-only event. Tests whose names contain "section" cover the new kind in the service.
- The web shows the step target through the existing `Plan` component of `@helios/ui`; extend its props if "Section N" needs it, with its fidelity test.
- One standard with Analysis: reuse what Analysis already has (component, hook, tool shape, wording pattern); when it lives inside `pages/analyses`, move it to a shared place and keep Analysis working, never copy it.
- The Assistant gets nothing a person does not have: no endpoint, check or state that exists only for it.
- Vocabulary: Assistant, Conversation, Plan; never "chat". No protected health information, tool input, tool result or text in any log.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The tools that write a section (ticket `02-report-page-tools`).
- Changing rows 146 or 160 for analysis plans.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- `pnpm --filter @titration/web check` and `pnpm --filter @titration/web test` are green.
- `pnpm --filter @helios/ui check` and `pnpm --filter @helios/ui test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
