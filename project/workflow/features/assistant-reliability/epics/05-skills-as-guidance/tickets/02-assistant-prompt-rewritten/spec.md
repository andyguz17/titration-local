# Ticket 02 · Assistant prompt rewritten

Feature: `assistant-reliability` · Epic: `05-skills-as-guidance` · Size: M · Depends on: `02-validator-writes-ok/03-assistant-prompt-without-template-lines`, `04-data-profile-before-plan/03-plan-needs-the-profile`, `05-skills-as-guidance/01-analysis-type-skills-removed`

## Read first

- `AGENTS.md` (rules 1, 8, 9, 13, 15)
- `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- `docs/modules/02-analysis/analysis-assistant/brief.md` and `analysis-plans/brief.md` (what the Assistant does on the page; every behaviour there stays)
- `docs/design/05-pending.md`, rows 114, 123, 124, 146, 147 and 157 to 160
- `services/assistant/.agent/README.md` (under 150 lines, vocabulary)
- `services/assistant/.agent/agents/assistant.md` (the whole file, as left by tickets `02/03`, `04/03` and `05/01`)
- `services/assistant/.agent/agents/block-author.md` (as left by `03/03`)
- `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts`

## Requirement

`assistant.md` describes one generic cycle and names nothing memorised.

- A section "The cycle" states, for any request that changes an analysis: **explore** (read the page with `describe_page` and `read_analysis`, read the data with `titration_get_data_profile`, and the views a block will use with their columns), **plan** (one Plan, built only from what the profile holds, confirmed once), **build** (one block per step through the block author, who tests the block before returning; the Assistant writes it to the page), **verify** (run on the page; the service marks the step done from the run and refuses otherwise; a failed run follows the fix flow), **report** (only what the tools returned: the run lines, the counts of `read_analysis`, versions and runs). The existing sections are kept or merged under it; no rule of the Plan, the block flow, the failing block, asking, delegating, creating, versions and lifecycle is lost.
- Every sentence that names an analysis kind, a view, a column or a block list to offer is removed or made generic: the "Offer block 2" examples become "breakdowns by the columns the profile shows as filled, a trend over the period column, the most common values of a category"; "For tests pending at discharge offer…" is gone.
- No sentence tells the Assistant what a kind of analysis usually needs; it asks the person or reads the data.
- The file stays under 150 lines, English, product vocabulary (Assistant, Conversation, Plan, Organization, Save version).
- Tests: `agent-knowledge-files.spec.ts` asserts the cycle's five words appear as headings or bold leads in order, that the file contains none of `discharge`, `pending test`, `TPAD`, `service line` as an example, `v_`, `encounters`, `lab_`, `test_catalog`, and that every behaviour sentence the spec already checks (Plan rule, three runs, ask with options, save only as last step on New analysis, rename after accept) still holds.

## Acceptance

1. Given `assistant.md`, then it has a "The cycle" section naming explore, plan, build, verify and report, in that order, each with the tools or gate that makes it true.
2. Given `assistant.md`, then `grep -i "discharge\|TPAD\|pending test\|v_pending\|encounters\|lab_orders\|test_catalog"` matches nothing, and the "Offer block 2" guidance names no analysis kind.
3. Given `assistant.md`, then every rule the knowledge tests asserted before this ticket still passes, except those tickets `02/03`, `04/03` and `05/01` changed on purpose.
4. Given `wc -l`, then below 150.
5. Given `pnpm --filter @titration/assistant test`, then it is green and includes the tests of 1 and 2.

## Constraints

- Rewrite in place; no second file, no `-v2` (AGENTS.md rule 4).
- The block author's file changes only if a sentence there names an analysis kind (none expected after `03/03`).
- English; no prompt text in TypeScript.

## Out of scope

- The block skills, `page-home` and `titration-overview` (ticket 03).
- New behaviour: the cycle describes what the earlier epics built.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass.
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Nothing committed; the report lists the files touched.
