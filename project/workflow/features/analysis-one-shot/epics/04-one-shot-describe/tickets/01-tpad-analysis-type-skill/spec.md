# Ticket 01 · TPAD analysis-type skill

Feature: `analysis-one-shot` · Epic: `04-one-shot-describe` · Size: M · Depends on: `01-knowledge-library/03-skills-rewritten-to-the-template`

## Read first

- `AGENTS.md` (rules 1, 2, 6, 8, 9, 13)
- `.agents/skills/backend/SKILL.md`
- `services/assistant/.agent/README.md`, `skills/TEMPLATE.md`, `skills/analysis-types/README.md`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-one-shot/research/tests-pending-at-discharge.md` (the source material)
- `docs/reference/15-first-analysis-tests-pending-at-discharge.md` (definition, measures, views)
- `packages/fhir-load/README.md` (the seven views and their columns as the data has them)
- `services/assistant/.agent/agents/assistant.md`, `block-author.md`
- `services/assistant/src/conversation/infrastructure/skill-library.ts` (on-demand loading by description), `delegate-tool.ts` (`context`)
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`
- `/home/andres/Helios/titration/.claude/workflow/features/analysis-one-shot/brief.md` (decisions 1, 9, 13)

## Requirement

The first analysis-type skill, `services/assistant/.agent/skills/analysis-types/tests-pending-at-discharge/SKILL.md`, kind `analysis-type`, written to the template:

- `description`: one line that lets the orchestrator recognize the subject from plain words ("tests pending at discharge, unresulted tests when the patient leaves, results returning after discharge, TPAD").
- `## Use when`: the request is about tests ordered during a stay without a result at discharge, in any wording; not for other laboratory utilization questions.
- `## Know`: what the analysis is about in three lines; the precise definition of pending (final, amended, corrected count as resulted; cancelled and entered-in-error excluded; add-on orders after discharge are separate); the ranges the literature gives, as ranges, for context only.
- `## Usually matters`: grain and denominators (rate = discharges with at least one pending test over discharges); the dimensions people usually look at (week, service line, provider); which tests (volume, category, turnaround class, send-out); when ordered (day of discharge); what happened next (hours to result, never resulted, abnormal share); the cost angle and what the data can and cannot say about it; follow-up when the data has it. Written as "what usually matters", never as a block list or a sequence.
- `## Avoid`: imposing these measures when the person asked for something narrower; listing raw rows in the Document; confusing orders with discharges; inventing prices or owners the data lacks.
- `## Check`: the denominators come from the encounters view; every view and column named exists (the seven views and `v_pending_at_discharge` columns from the README); the period parameters are bound.
- `## Pitfalls`: from the research note (thousands of rows in the pending list; SQLite date idioms; empty result on a narrow filter; chart on an existing output).

Under 150 lines, essentials first, no person, hospital or customer name, no literature citation by author. The index gains the row.

Orchestrator knowledge (`assistant.md`): when the request matches an analysis-type skill's description, it loads that skill before drafting the Plan (on demand, as any skill) and passes the relevant lines, as `context`, to each block-author task of that Plan; when nothing matches, it loads none and never applies one by habit. This is a general rule for the folder, not a TPAD rule. Under 150 lines; the knowledge-files test asserts the rule and the skill's sections.

## Acceptance

1. Given the worktree, when a person opens the skill, then it has the template's sections for kind `analysis-type` (`## Usually matters` and `## Pitfalls` present, `## Do` absent), is under 150 lines, and names no person or author.
2. Given the service running on New analysis, when a turn describes pending tests at discharge in other words ("labs that come back after the patient already went home"), then the stored turn's `steps` include a `skill` entry for `tests-pending-at-discharge` before `confirm_plan`, and the Plan's steps mention a rate with discharges, which tests, and time to result in some wording.
3. Given a turn on New analysis about another subject (results per ordering provider per month), then no `skill` step names `tests-pending-at-discharge` and no step title mentions discharge or pending.
4. Given a Plan drafted with the skill, when a block-author task is delegated, then the task's `context` carries lines from the skill (visible in the stored step input, never in logs).
5. All assistant tests green; the index test passes with the new row.

## Constraints

- The skill informs; it never prescribes a block list, a step order or a template. The template's rule for `analysis-type` is the test's rule.
- English, product vocabulary; the fictional Northgate Health is the only named organization, and only if needed.
- No change to tools or to the web.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Other analysis types.
- A "validated by" field or any review workflow.
- The save-and-run ending of Describe it (ticket 02).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
