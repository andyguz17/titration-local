# Ticket 04 · Create from the Conversation and offer block 2

Feature: `analysis-assistant` · Epic: `04-assistant-in-analysis` · Size: M · Depends on: `04-assistant-in-analysis/03-block-authoring-skills-and-agent`

## Read first

- `/home/andres/Helios/titration/.claude/workflow/features/analysis-assistant/brief.md` (decisions 5, 7)
- `docs/modules/02-analysis/analysis-assistant/brief.md` (Scope: after creating an analysis, the Conversation offers block 2; the library answer offers Start an analysis from it)
- `AGENTS.md` (rules 1, 2, 9, 11, 13)
- `docs/design/modules/02-analysis/brief.md`, "Walkthrough and why" points 1 and 2 (Main-Answer, Create-First: block 1 "The data" Not in document; block 2 offered: by service line, by week, tests most often pending; Name this analysis), `docs/design/mockups/analysis/Create-First.dc.html`, `Main-Answer.dc.html`
- `docs/modules/02-analysis/analysis-workbook/brief.md` (New analysis from the TPAD template or from the data; folders)
- `services/assistant/.agent/` (the orchestrator, `page-home`, `page-analyses`, `tool-choice`), `services/mcp/README.md` (`titration_create_analysis_from_template`, `titration_create_analysis_from_data`, `titration_list_folders`, `titration_list_views`)
- `apps/web/src/pages/analyses/AnalysesLanding.tsx`, `apps/web/src/pages/analyses/` new analysis page (what the person fills in: name, folder, template or view)

## Requirement

Content and flow, in files, so the Assistant creates an analysis the way the person does and then helps with the first blocks.

Orchestrator and guides (`assistant.md`, `page-home`, `page-analyses`, `titration-overview`):
- Create: when asked to create an analysis, gather what New analysis needs (name, folder, template or a view for "from the data"); ask one short question for what is missing (the folder when there are several, the source when unclear); then plan in one sentence ("Create <name> in <folder> from the TPAD template and open it"), `confirm_plan`, `titration_create_analysis_from_template` or `_from_data`, `navigate` to its Editor, and answer with the offer of block 2.
- Offer block 2: after creating (or when the open analysis has only block 1), the answer lists two or three concrete next blocks drawn from the analysis's views (`titration_list_views` for it): for the TPAD template "Pending rate by service line", "Pending rate by week", "Tests most often pending"; for an analysis from a view, breakdowns by its columns. Each option is one line the person can answer with a number or a name; the Assistant then runs the block flow of ticket 03 with one plan.
- From an answer with data: when an answer in the library (page kind `analyses`) or on Home came from `hfs_run_sql` or a sample-rows tool, the answer ends with the offer "Start an analysis from it?"; a yes creates an analysis from the data with that query as block 1 through `titration_create_analysis_from_data` when the data came from a view, or `titration_create_analysis_from_template` plus a first SQL block when it came from a query, then opens it.
- Naming: an analysis created without a name is created as "Untitled" and the answer offers "Name this analysis"; renaming uses the page's own rename when one exists, otherwise the Assistant says it cannot rename yet (no rename route exists in Titration today; say so plainly).

## Acceptance

1. Given Home and the request "Create an analysis called Weekly pending rate in the first folder from the TPAD template and open it", when accepted, then the steps are `confirm_plan`, `titration_create_analysis_from_template`, `navigate`; the browser is on the new Editor; the lines read "Created Weekly pending rate in <folder>" with Open and "Opened Weekly pending rate · Editor"; the answer offers at least two of the three TPAD options.
2. Given the library and "Create an analysis called Test two", when there are several folders, then the Assistant asks which folder before any plan; after "the first one", the plan card appears.
3. Given the new analysis with block 1 only, when the person answers "by week", then the block flow runs (`confirm_plan`, `titration_add_block`, `delegate_block-author`, `set_block_code`) and block 2 appears with "Unsaved changes".
4. Given the library and "How many patients are in the first view? Use hfs_run_sql.", when answered, then the answer ends with "Start an analysis from it?"; given "yes", then an analysis is created, opened, and its block 1 holds that query (as unsaved code or stored code, either shown in the Editor).
5. Given the request "Rename it to Pending weekly", when it runs, then the Assistant answers that renaming is not available yet and changes nothing.

## Constraints

- Nothing is created before `accept`; a question for missing input is a plain answer, not a plan card.
- Vocabulary: analysis, folder, block, Document, Not in document.
- No prompt text in TypeScript; no new client tool or MCP tool.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- Describe it with a Plan (`analysis-plans`); the Explore tool `start_analysis` (Explore, pending row 54); "Add to an analysis" from the library answer into an existing analysis (covered by the block flow when the person names the analysis; no special offer).

## Definition of done

- Tests for the new behaviour pass and the existing ones still pass (the `.agent` file test).
- `pnpm --filter @titration/assistant check` and `pnpm --filter @titration/assistant test` are green.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
