# Assistant reliability

Slug: `assistant-reliability` · Created: 2026-11-03 · Branch: `feat/assistant-reliability` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`

## Request

Three runs of the same "tests pending at discharge" request on dev gave three different results: one Plan step failed and was not recovered, one run produced a chart whose spec the backend accepted but the page could not draw, and one worked. Non-deterministic is acceptable; delivering something broken is not. The Assistant must always deliver things that work: a chart is not done until it really draws on screen. It needs deterministic feedback on whether what it did works, probably a new tool. Skills must describe tools and workflows as guidance, never scripts: no hardcoded "use this view" or "this view has these columns", no memorised analyses or names. The Assistant explores the data it has (views and what each exposes) every time, because data and views change. The TPAD analysis-type skill goes away. Generic processes with full understanding of the application, so the agent uses every tool correctly and never returns broken results or plans built blind.

## Understanding

When this is done, the system decides whether a block works, not the model. A chart that the page cannot draw fails its run with the same reasons the page shows. The page tools tell the Assistant exactly what is on screen, and a Plan step is marked done by the service, with a line written from the run, only when the block ran ok; the Assistant cannot mark it itself. The block author tests every block privately before anything reaches the page, leaving no runs behind. No Plan with steps is proposed before the Assistant has read a profile of the Organization's data, so steps only promise what the data holds. The analysis-type skills are gone, every prompt and skill is free of view, column and analysis names, and the orchestrator follows one generic cycle: explore, plan, build, verify, report from what the tools returned.

## Scope

In:
- A chart block whose data breaks the drawing rules fails its run with the page's reasons; compute blocks that output a chart too.
- The "data as of" line disappears instead of printing NaN when a result has no date.
- `run_block`, `run_analysis` and `read_analysis` report per block what the page shows: drawn, failed with reasons, not run.
- `plan_step done` for a block step is refused by the service unless the block's last run in that step was ok; the service writes the step line from the run.
- A try endpoint and MCP tool that executes one block of any type against the latest run's outputs without persisting a run; the block author tries every block before returning, at most five tries per task.
- An Organization-wide data profile endpoint and MCP tool; `confirm_plan` with steps is refused until the profile was read in the turn; the profile goes to the block author as context.
- The TPAD skill, the analysis-types folder and every TPAD mention leave the Assistant's knowledge; prompts and block skills become generic; the orchestrator's instructions describe the explore, plan, build, verify, report cycle.

Out:
- An eval harness, case studies and a model judge: dropped by the person on 2026-11-03; Jev is tracked in issue #88 as a future improvement.
- Richer feedback while the Assistant works (collapsing the trace, spinners): issues #59 and #60.
- Giving the Assistant the values of a run, not only counts: issue #43.
- A clinical glossary replacing the analysis-type skills: not now; built later if needed.
- Organization overrides of prompts and skills (ADR 0020 deferral).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Who decides that a step is done: the model or the system? | The system. The service refuses `plan_step done` without an ok run of the block in that step and writes the line from the run. The model works until the validator says ok. | Three runs gave three results because the model graded itself. A deterministic gate removes the randomness. |
| 2 | Can a Plan with steps exist before the data was explored? | No. `confirm_plan` with steps is refused until the data profile was read in the turn. The Plan is built on evidence. | The failed step promised a split by a column that was empty in every row. |
| 3 | What does the person see while the block author tries privately? | Nothing new: tries are not recorded and never appear in Runs; the Assistant keeps working with its usual spinner. | Simplicity; better feedback is issue #59. |
| 4 | Keep the analysis-type skills as a clinical glossary? | No, delete them. | Test without them; a glossary can come later if needed. |
| 5 | One feature or several? | One feature, five epics in dependency order, one pull request. | Everything depends on the same contracts. |
| 6 | Where do the chart data rules live? | In both: the TypeScript validator stays the reference for the page; C# gets the same rules; one shared JSON case file proves both agree. | The backend is .NET; sharing code is not possible, sharing cases is. |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | Shared chart data cases next to the chart schema; the data validator is the reference | `packages/ui/src/components/chart/chart-spec.ts`, `packages/ui/schemas/chart-spec.v1.json`, `.agents/skills/ui/SKILL.md` |
| `services/titration` | Chart data rules in the run, the try endpoint, the data profile endpoint | `services/titration/README.md` (Analysis runs, Chart blocks, Compute blocks), `services/titration/Titration.Application/Analyses/Runs/Execution/ChartSpecs.cs`, `services/titration/Titration.Application/Analyses/Runs/RunBlockHandler.cs`, `services/titration/Titration.Application/Analyses/GetViewProfile/`, `.agents/skills/backend/SKILL.md`, `docs/decisions/0019-analysis-runs-execution.md` |
| `services/mcp` | Two new tools | `services/mcp/README.md`, `services/mcp/Titration/RunTools.cs`, `services/mcp/Titration/ViewTools.cs` |
| `apps/web` | Page tools report the shown verdict; data as of guard | `apps/web/src/pages/analyses/analysis-run-tools.ts`, `apps/web/src/pages/analyses/analysis-tools.ts`, `apps/web/src/pages/analyses/blocks.ts`, `apps/web/src/pages/analyses/analysis-format.ts`, `.agents/skills/ui/SKILL.md` |
| `services/assistant` | The done gate, the profile gate, the try cap, prompts and skills | `services/assistant/README.md`, `services/assistant/.agent/README.md`, `services/assistant/src/conversation/tools/plan-step.ts`, `services/assistant/src/conversation/tools/block-run-count.ts`, `services/assistant/src/conversation/infrastructure/new-analysis-plan.ts`, `services/assistant/.agent/agents/*.md`, `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` |
| `docs` | Pending rows | `docs/design/05-pending.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-chart-rules-in-run` | The run applies the page's chart data rules and fails with its reasons; no "data as of NaN" | 3 |
| `02-validator-writes-ok` | The page tools tell the truth and the service writes the OK of a step | 3 |
| `03-try-block` | The block author tests every block privately; nothing is recorded | 3 |
| `04-data-profile-before-plan` | No Plan with steps without the data profile | 3 |
| `05-skills-as-guidance` | Skills and prompts as guidance: no analysis types, no names, one generic cycle | 3 |

## Design gaps recorded

Rows 158 to 161 of `docs/design/05-pending.md`: chart data rules shared by run and page; try execution without a run; the data profile as the condition of a Plan and the service writing the step line; analysis-type skills retired (row 148 superseded by 161).

## Open questions

None. The briefing does not end with open questions.
