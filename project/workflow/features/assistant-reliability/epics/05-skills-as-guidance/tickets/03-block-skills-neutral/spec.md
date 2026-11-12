# Ticket 03 · Block skills neutral

Feature: `assistant-reliability` · Epic: `05-skills-as-guidance` · Size: S · Depends on: `03-try-block/03-block-author-tries-before-returning`

## Read first

- `AGENTS.md` (rules 1, 8, 9, 13, 15)
- `services/assistant/.agent/README.md`, `.agent/skills/TEMPLATE.md`
- `services/assistant/.agent/skills/blocks/analysis-sql/SKILL.md`, `analysis-chart/SKILL.md`, `analysis-compute/SKILL.md`, `analysis-commentary/SKILL.md`
- `services/assistant/.agent/skills/pages/page-home/SKILL.md`, `product/titration-overview/SKILL.md`
- `packages/ui/schemas/chart-data-cases.v1.json` (the rules a chart's data must meet)
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`

## Requirement

The block skills and the two product files teach how, never what.

- `analysis-sql`: examples use neutral names (`category`, `bucket`, `total`, `rate`), never a view or column of a product dataset; a "Know" line states the unique-x rule: the column a chart will use as its x is unique per row because the query groups by the exact expression it outputs (a week label and its start date come from one expression, never from two that disagree at the turn of a year); the "Check" keeps `hfs_run_sql` with a small limit and the try of the whole block (ticket `03/03`); the closing-sentence example names no product measure.
- `analysis-chart`: the three examples use neutral dataset and field names; a "Know" line lists the data rules in plain words (unique ids on x, finite numbers or null, rates within range, bars at zero or more, within the explicit domain, within the budgets) and says the run refuses a chart that breaks them with `Chart data cannot be drawn`; "Do" says to try the chart after the earlier blocks ran.
- `analysis-compute` and `analysis-commentary`: swept for any view, column or analysis-kind name; examples neutral.
- `page-home`: any sentence that offers an analysis kind or names its views is removed; the page guide describes the page and the profile as the first read (ticket `04/03`).
- `titration-overview`: the product is described without naming a kind of analysis as the one to do; a seeded sample may be named as a sample, not as guidance.
- Tests: `agent-knowledge-files.spec.ts` asserts that no file under `.agent` contains `v_pending`, `pending_at_discharge`, `encounters`, `lab_orders`, `lab_results`, `test_catalog`, `providers` as a table, `TPAD` or `pending rate`, and that `analysis-sql` and `analysis-chart` contain the unique-x rule.

## Acceptance

1. Given `grep -r -i "v_pending\|pending_at_discharge\|encounters\|lab_orders\|lab_results\|test_catalog\|TPAD\|pending rate" services/assistant/.agent`, then no match.
2. Given `analysis-sql`, then a sentence states the unique-x rule and the "Check" names both `hfs_run_sql` and the try.
3. Given `analysis-chart`, then the data rules are listed and `Chart data cannot be drawn` is named.
4. Given every file touched, then under 150 lines and following the template's sections for its kind.
5. Given `pnpm --filter @titration/assistant test`, then it is green and includes the tests of 1 to 3.

## Constraints

- English, product vocabulary; no prompt text in TypeScript.
- Keep every how-to that is not a product name: SQLite dialect notes, parameters, output naming, limits.

## Out of scope

- `assistant.md` and `block-author.md` (tickets 02 and `03/03`).
- The page guides other than `page-home`, unless a grep of 1 finds a name there (then that one line is swept and reported).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
- `service_line` is allowed: `:service_line` is a bound SQL parameter of the tool contract (SqlTables.cs, ParameterFilter.cs), not a product name. Decided by the orchestrator on 2026-11-03 under the constraint above (keep parameters).
