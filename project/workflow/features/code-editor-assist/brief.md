# Code editor: format, problems, suggestions and palette

Slug: `code-editor-assist` · Created: 2026-11-10 · Branch: `feat/code-editor-assist` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/code-editor-assist` · Slot: 4 (web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400)

## Request

`gh issues: 115, 106`. Issue #115: "Code editor: no formatting, no error marks and no editing help; a chart JSON spec arrives on one line and cannot be read". Issue #106: "Research: richer syntax highlighting for SQL and Python code". During the briefing the product owner widened it: the editor should be "relatively complete", with the checks delegated to the server, real messages for syntax errors, a notice for resources that do not exist and autocomplete only of resources that exist.

## Understanding

The one code editor of the product stops being a coloured text box. Code the Assistant delivers always arrives laid out, by a deterministic service, while code a person types is saved exactly as written and is formatted only when they press Format. As they edit, the editor marks syntax errors and names that do not exist, explains them, offers the closest name or the Assistant, and suggests the views, columns and earlier outputs that exist. Code has one palette, the same in the editor and in read-only code, in light and dark.

## Scope

In:
- A code service inside titration: format, diagnose, and the resources a block can reach, for JSON, SQL and Python.
- Automatic formatting at every door of the Assistant (page tool, MCP tools); seeded samples stored formatted.
- Format button and Shift+Alt+F in Analysis, Transforms and CDS Hooks.
- Problems (syntax in the three pages; missing resources in Analysis) with hover message, Ctrl+. and right-click actions, "Change to" and "Fix with the Assistant".
- Suggestions of views, columns and earlier outputs in Analysis.
- Matching brackets, closing brackets and quotes, indentation, folding.
- The nine syntax roles with the new palette in the editor and in read-only code; tokens of the design system changed.
- The Analysis canvas, brief, design system and one ADR.

Out:
- Formatting on save or while typing, and any migration of stored code (decisions 2, 3, 17).
- Plain-words rewriting of tool messages (decision 13).
- Suggestions of keywords, functions, parameters or saved SQL queries (queries are not referenceable from a block, Explore brief).
- Suggestions and resource problems in Transforms and CDS Hooks: nothing there resolves against a list the service holds.
- The Transforms, CDS Hooks and Explore canvases (pending row 181) and `apps/mvp`, which has its own editor.
- Schema validation of chart specs in the editor: Run block stays the only place that says what the service answered.
- Permissions per view: roles are pending (row 97); suggestions list the Organization's views.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Who lays out code that arrives on one line? | A deterministic piece, never the model, at the moment the Assistant delivers the code. The editor does not reformat on open. | Transparent and auditable: what is stored is what is shown, copied and compared in History. |
| 2 | What happens to code a person types? | It is saved as written. Only code delivered by the Assistant is formatted automatically. | Nothing hidden happens while a person works; formatting their code is their choice. |
| 3 | Is anything reformatted while typing? | No. Format is a visible action and a shortcut. | Formatting on each keystroke interferes with writing. |
| 4 | Which languages? | JSON, SQL and Python, all in this feature. | "We support everything we write." |
| 5 | Where does the formatter live? | In the titration service, as a code service with one adapter per language; not in the browser, not a new deployable. | One implementation for the page tool, the MCP tools and the person's Format; pinned versions; no bundle weight. |
| 6 | How does it relate to the Python runtime? | Fully independent of the analysis runtime and of any external runtime (the one Álvaro builds): its own pinned tools, runner and limits. Reuse is allowed through the adapter if it ever avoids duplication. | They change for different reasons; the runtime defines what people's code runs with. |
| 7 | Which tools? | JSON in .NET; Python with Ruff; SQL formatting with sqlparse; SQL problems with SQLite itself. | Measured in a spike: sqlglot rewrites SQL, sqlfluff is slow and rejects valid SQLite, sql-formatter needs Node inside .NET; sqlparse never changed a token. |
| 8 | Which editor? | CodeMirror 6 stays (ADR 0012). | Everything asked for is an official extension; Monaco is far heavier. |
| 9 | Where is Format on the screen? | A button in the bar of the editor after Copy, plus Shift+Alt+F, in every page that edits code. | It travels with the editor; the block menu exists only in Analysis. |
| 10 | How complete is the editor? | Problems with the tool's real message computed in the service, a notice when a view, column or earlier output does not exist, and autocomplete only of resources that exist. Autocomplete was out of scope in #115 and the owner brought it in. | "The experience of a common editor"; the service has the context. |
| 11 | How do suggestions behave? | They open where a resource goes and on Ctrl+Space, with columns; nothing changes until the person picks. | The only way to discover what exists. |
| 12 | What do Ctrl+. and right click offer? | The message, "Change to <closest existing name>" and "Fix with the Assistant". Right click replaces the browser menu only on a problem. | The tools give messages, not fixes; the catalog and the Assistant can. |
| 13 | In what words are the messages? | The tools' own (SQLite, Ruff), as drawn on E1 to E3; resource messages reuse the wording a run already gives. | Accepted as drawn; honest and traceable. |
| 14 | One feature or two? | One feature, as many epics as needed. | It is worked in one go. |
| 15 | Which palette? | Option B: blue keywords and literals, warm strings, green numbers, teal parameters, JSON keys and types, near-text operators and punctuation, grey italic comments; the dark theme takes the same roles and loses its lilac. One font weight. | Purple does not fit the product; bold misaligns with the rest; the first proposals were too close to today. |
| 16 | Editor and read-only code? | The same palette and the same nine roles in both. | A formatted spec reads the same everywhere. |
| 17 | What about code already stored on one line? | Nothing to migrate: everything stored today is wiped on deploy. Seed sources are stored formatted. | No old data exists at this stage. |
| 18 | Future doors of the Assistant? | When the Assistant can write in CDS Hooks and Transforms, the same rule applies to those doors. | One rule for every door. |
| 19 | Fold control and marks? | Fold controls always visible by the line number; on a line with a problem the problem mark wins. | As drawn on H1. |
| 20 | When are problems computed, and how is the catalog read? | After a pause in typing (500 ms). The view catalog is cached per Organization for 30 seconds. | Not on every key; not a call to the FHIR server on every pause. |

Design was decided on the proposal canvas "Analysis · proposal 2026-11-10 · code editor" (https://claude.ai/artifact/4sEAxUzohDosJzTsDDU9c9, generator `proposal.py` in this folder), confirmed artboard by artboard and as a whole on 2026-11-10. Epic 01 folds it into the Analysis canvas and the brief; the orchestrator publishes the regenerated Analysis and Design System canvases and deletes the proposal canvas.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design`, `docs/decisions` | Fold the proposal; ADR "Code service" | `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/modules/02-analysis/brief.md`, `docs/design/mockups/analysis/build_analysis.py`, `docs/design/mockups/design-system/` |
| `services/titration` | Code tools environment, Format, Diagnose, code resources, light view catalog, seeds | `.agents/skills/backend/SKILL.md`, `services/titration/Titration.Infrastructure/Analyses/README.md`, `Titration.Application/Analyses/Runs/Execution/`, `Titration.Infrastructure/Hfs/`, `services/titration/Dockerfile`, `apphost/apphost.cs` |
| `services/mcp` | `titration_add_block` and `titration_save_version` format code | `services/mcp/Titration/BlockTools.cs`, `VersionTools.cs`, `services/mcp/README.md` |
| `services/assistant` | One sentence in the agent instructions; chart skill examples | `services/assistant/.agent/agents/assistant.md`, `.agent/skills/blocks/analysis-chart/SKILL.md` |
| `packages/ui` | Format part, problems, suggestions, editing help, nine roles, theme values | `.agents/skills/ui/SKILL.md`, `packages/ui/src/components/code-editor/`, `packages/ui/src/themes/helios.css`, `docs/decisions/0012-helios-ui-component-library.md` |
| `apps/web` | Page tool formats; Format, problems and suggestions wired in Analysis, Transforms, CDS Hooks | `apps/web/src/pages/analyses/BlockDetail.tsx`, `analysis-tools.ts`, `apps/web/src/pages/transforms/TransformCode.tsx`, `apps/web/src/pages/cds-hooks/NewHook.tsx` |
| `.github`, `apphost` | The code tools environment in CI filters, the uv cache key and Aspire | `.agents/skills/aspire-apphost/SKILL.md`, `.github/workflows/ci.yml` |

Parallel work: `analysis-chart-kinds` (issue #97, slot 1, not started) rewrites the chart samples, the chart skill of the Assistant and the ChartSpec. This feature does not touch the ChartSpec or its schema; the seeds and the skill examples overlap, and whichever merges second resolves the conflict. Both may take the same ADR number and pending row number (181): renumber at merge.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design-fold` | The design carries the decisions: The decisions taken on the proposal canvas "Analysis · proposal 2026-11-10 · code editor" live in the repository: an ADR for the code service, the Analysis canvas sources and brief with the editor as agreed, and the design system with the new syntax colours. | 2 |
| `02-code-service-format` | The code service formats JSON, SQL and Python: The titration service answers a request to format code in the three languages the editor writes, with one deterministic result, from tools pinned in their own environment. | 2 |
| `03-assistant-deliveries-formatted` | Code delivered by the Assistant arrives formatted: Whatever door the Assistant uses to deliver code in an analysis, the code a person finds in the editor is laid out by the code service, and the seeded samples are stored laid out too. | 3 |
| `04-format-in-the-editor` | Format in the editor: In every page that shows the code editor for editing, a person formats the code with the Format button after Copy or with Shift+Alt+F, and sees what happened. | 2 |
| `05-palette-and-editing-help` | One palette, and editing help: Code has the same nine colours in the editor and in read-only code, in light and dark, with the agreed blue-and-warm palette; and the editor matches brackets, closes brackets and quotes, keeps indentation and folds sections. | 2 |
| `06-problems-in-the-code` | Problems in the code: While a person edits code, the editor marks what is wrong where it is wrong: a syntax error with the tool's message, or a view, column or earlier output that does not exist. | 4 |
| `07-suggestions` | Suggestions of what exists: While a person types where a resource goes, or on Ctrl+Space, the editor lists the resources that exist: the views of the Organization and their columns, and the outputs of earlier blocks. | 3 |

## Design gaps recorded

Row 181 of `docs/design/05-pending.md` (commit d80d6d47 on `feat/code-editor-assist`): the Transforms, CDS Hooks and Explore canvases still draw the editor without Format and with the earlier colours; they take both at their next full regeneration.

## Open questions

None. The briefing does not end with open questions.
