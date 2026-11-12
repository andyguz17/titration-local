# Ticket 05 · Fix a failed block on request

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Size: S · Depends on: `04-assistant-in-analysis/03-block-authoring-skills-and-agent`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 5, 7)
- `docs/modules/02-analysis/analysis-assistant/brief.md` (Fix with assistant: the entry point is a button that waits for pending row 16; the capability is here)
- `AGENTS.md` (rules 1, 2, 9, 11, 13)
- `docs/design/modules/02-analysis/brief.md`, "States" (Error: the row turns red with a one-line reason; the detail offers Quick fix, Fix with assistant, Show details)
- `docs/design/05-pending.md` row 16
- `apps/web/src/pages/analyses/BlockFailureNotice.tsx` (what the error shows: the reason, the traceback behind Show details)
- `services/assistant/.agent/` (the orchestrator, `page-analysis-editor`, `analysis-sql`, `analysis-compute`, `block-author.md`)

## Requirement

Content only: the flow for "fix block N" written into the orchestrator, the Editor guide and the block author, so a failed block is explained and repaired through the existing tools.

- Orchestrator: when the person asks to fix a block, or asks why a block failed, first `read_analysis` (the block's `error`), explain the error in plain words in one or two sentences (what went wrong, not the traceback), then, if asked to fix it, plan in one sentence ("Rewrite block 3 and run it"), `confirm_plan`, `delegate_block-author` with the current code and the error text, `set_block_code`, `run_block`, and report the outcome. If the new run fails too, say so and stop; do not loop more than once without asking.
- `page-analysis-editor` guide, States: the error state's texts and that the Assistant fixes it on request.
- `block-author.md`: a "fix" task includes the error; it tests SQL before returning and says what it changed in one sentence.
- Why a block failed without a fix request: explain and offer "Shall I fix it?" without a plan card.

## Acceptance

1. Given block 1 with code `select * from no_such_view`, run from the page so its row is red, when the person sends "Why did block 1 fail?", then the answer explains that the view does not exist, in plain words, with no traceback, and offers to fix it; no plan card appears.
2. Given "Fix it", when accepted, then the steps are `confirm_plan`, `delegate_block-author`, `set_block_code`, `run_block`; block 1 shows "Unsaved changes", then a result; the row is no longer red; the lines read "Wrote block 1 · unsaved" and "Ran block 1 · ok".
3. Given a block whose fix fails again (a compute block referencing a block that does not exist, if the author cannot repair it), when the turn ends, then the Assistant says the run failed again and asks how to proceed; no third attempt in the same turn.
4. Given the `.agent` files, when `grep -n "fix" services/assistant/.agent/agents/assistant.md services/assistant/.agent/skills/page-analysis-editor/SKILL.md services/assistant/.agent/agents/block-author.md` runs, then each file has the flow.

## Constraints

- No new tool, no code outside `.agent`.
- The Fix with assistant button is not added (pending row 16, `analysis-assistant-part-2`).
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Quick fix; Show details; errors of scheduled runs (Runs page) beyond explaining them when asked.

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (the `.agent` file test).
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No TODOs.
- Nothing committed; the report lists the files touched.
