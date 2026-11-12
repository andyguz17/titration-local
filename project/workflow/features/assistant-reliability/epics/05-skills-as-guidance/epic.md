# Epic 05 · Skills as guidance

Feature: `assistant-reliability` · Status: see `state.json`

## Goal

The Assistant's knowledge carries no script. The analysis-type skills and their folder are gone, with every mention of tests pending at discharge, of a view, of a column or of a block list to offer. The orchestrator's instructions describe one generic cycle for any request that changes an analysis: explore the data through the profile, plan only what the data holds, build each block through the author who tests it, verify on the page where the service writes the OK, report only what the tools returned. The block skills teach SQL and charts with neutral examples and the rule that makes the chart of the request impossible to repeat: the field a chart uses as its x is unique per row because the query groups by the very expression it outputs.

## Why this is one testable unit

The entry points are the knowledge folder and the Conversation. A person greps the folder and finds no analysis name, no view name and no column name; the service tests are green. They describe the same request as before on New analysis, without any skill for it, and get a Plan that is built, verified and reported as the previous epics require.

## Start

Run from the worktree root `/home/andres/Helios/titration/.claude/worktrees/assistant-reliability`. Needs Docker, the .NET 10 SDK, the Northgate data in HFS and `ANTHROPIC_API_KEY` in the environment the stack inherits.

```sh
pnpm --filter @titration/assistant test
cd apphost && aspire run -- --Assistant:Enabled=true
```

Open: `http://localhost:5174/analyses/new`. Ready when: `GET http://localhost:3000/health` and `GET http://localhost:5162/health` answer 200.

## Scenarios

### S1 · Nothing memorised

- Given: the worktree
- When: the person greps `services/assistant/.agent` for `discharge`, `TPAD`, `pending_at`, `v_pending`, `encounters`, `lab_orders`, `test_catalog` and `analysis-type`
- Then: no match; the folder `skills/analysis-types` does not exist; `pnpm --filter @titration/assistant test` is green.

### S2 · The same request without the skill

- Given: New analysis with the Assistant open
- When: the person describes "labs that come back after the patient went home: how often, by unit and week, which labs, and how long they take" and approves the Plan
- Then: the Plan is built from the profile (epic 04), every block step ends done with a line from its run (epic 02), the chart draws, the analysis is saved as 0.1 and run; the closing answer reports counts read from the tools. If a step cannot be done, the Assistant asks with options rather than reporting it done.

### S3 · The chart's x is unique

- Given: the same analysis
- When: the person opens the query block that feeds the weekly chart
- Then: the week column the chart uses as x comes from the same expression the query groups by; the chart draws with no repeated week.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-analysis-type-skills-removed` | S | none | The TPAD skill, the `analysis-types` folder, its kind, index rows and tests are removed; pending row 148 superseded |
| `02-assistant-prompt-rewritten` | M | `02-validator-writes-ok/03`, `04-data-profile-before-plan/03`, `01` | The orchestrator's instructions describe the generic cycle, with no analysis, view, column or block list named |
| `03-block-skills-neutral` | S | `03-try-block/03` | `analysis-sql` and `analysis-chart` with neutral examples, the unique-x rule and no view or column names; `page-home` and `titration-overview` swept |
