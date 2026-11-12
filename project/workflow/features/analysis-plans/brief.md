# Analysis plans

Slug: `analysis-plans` · Created: 2026-10-25 · Branch: `feat/analysis-plans` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`

## Request

`docs/modules/02-analysis/analysis-plans/brief.md` (feature brief written by `/extract-features`, Status identified): "A person who does not know where to start describes the question to the Assistant. They write what they want to know, attach documents, and get an Untitled draft whose Conversation holds a Plan waiting for Approve plan; nothing is built until they approve. Longer work is delegated the same way: the Plan lists its steps, asks its questions inline, can be paused or stopped, and the page follows the current step by showing the block being worked on. This is the third way to start an analysis and the way the Home empty state offers."

## Understanding

New analysis gets a third way to start: Describe it to the Assistant. The person writes the question, attaches documents (PDF, images, text), and presses Draft the analysis. The Assistant reads the documents through a reader subagent, proposes a name and a Plan of up to eight steps in the Conversation, and waits. Approve plan creates the analysis with that name and runs the steps one by one; each step adds or changes one block as an unsaved change and the page shows the block being worked on. When the Assistant needs an answer it asks inline with option buttons and the block row says "Question in the Conversation". The only control is the composer's Stop; a stopped, disconnected or failed Plan shows what it did and a Continue button. Documents become a generic store in `services/titration` that any page and the Assistant can use. Home shows a Start here panel when the Organization has no analyses.

## Scope

In:
- Documents: upload, list, download and link to an analysis in `services/titration` (object storage behind an adapter, metadata in PostgreSQL), MCP read tools, the `document-reader` subagent, and the attach row in `@helios/ui`.
- `confirm_plan` extended with a name and up to eight steps; progress per step in the Conversation; the gate unchanged (nothing changes data before approval).
- Inline questions with options; Stop from the composer; Stopped line with reason and Continue; orphaned turns closed on restart.
- Describe it on New analysis (question, attach, examples, Draft the analysis); the Conversation opens on that page; Approve plan creates the analysis with its name and links the documents; the page navigates to the Editor.
- The Plan card in the dock (steps, progress, superseded, Stopped, Continue), the question card, "Question in the Conversation" on the block, the editable title in the head.
- Home Start here panel (template-agnostic) when the Organization has no analyses.
- Absent and unavailable states; vocabulary pass (Assistant, Conversation, Plan).

Out:
- Search inside documents (`search_context`), the "Documents it uses N" list and Add a document after a plan: `analysis-assistant-part-2` (it reuses the store built here).
- Word and Excel documents (need conversion): pending row 123.
- Pause of a Plan, rollback of what a Plan did: decided out (decisions 6 and 7).
- A Plan that keeps running after the page closes: decided out (decision 8).
- Task strips and marks on blocks: Tasks (pending row 43).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Attached documents here or in part-2? | Here, as a generic documents store for the Assistant and the product; part-2 reuses it | The upload lives on the New analysis page, outside the Assistant; nothing blocks it |
| 2 | Button that creates the draft | "Draft the analysis", hint "Creates a draft and opens it with the plan in the Assistant" | The artboard A3 draws it and it tells the truth; "Set it up" promised a setup that does not happen |
| 3 | What the Assistant does with a document | Documents are stored in titration (object storage behind an adapter, metadata in PostgreSQL). A `document-reader` subagent (Haiku) receives the file natively as a PDF, image or text block and answers a question about it through `delegate_document_reader`; the orchestrator never holds the file | Claude reads PDF and images natively (32 MB, 600 pages); the subagent keeps the orchestrator's context small |
| 4 | What accompanies Approve plan | Approve plan and Reject, no Edit plan. Typing a change marks the pending card Superseded and the Assistant presents a new Plan card | No editor to design; the composer is the way to change a plan |
| 5 | The analysis name | The Plan carries the name; approval applies it. The existing update of an analysis is extended to carry the name (endpoint and MCP tool), no title-only endpoint. The head title is editable in place (click, Enter saves, Esc cancels) | Untitled analyses would pile up; the name must be changeable any time; one update path, not two |
| 6 | Pause and Stop | No Pause and no Stop on the Plan. The composer's Stop (the square instead of Send while the Assistant works) stops a Plan like any turn. The Plan shows "Stopped after step N of M" with what it did; nothing is undone; the person deletes blocks or asks the Assistant to undo (it has the tools; runs stay as history) | One control everywhere; blocks are unsaved changes with their own undo paths; rollback is the piece that breaks most and is used least |
| 7 | A step that fails | Same as a Stop: "Stopped at step N of M" with the reason and Continue (retries that step) | One stopped state, three causes, one button |
| 8 | Closing the page with a Plan running | The Plan stops (the server already aborts the turn when the client goes); on return the Conversation shows where it left off and Continue resumes from the next step without a new approval; the Assistant re-reads the analysis first. Orphaned pending turns are closed as stopped on service start | Nothing runs hidden; no reattach contract needed |
| 9 | Limits | At most 8 steps per Plan, one block per step, no time limit; the tool rejects a longer plan and asks the model to condense | Small batches the person can follow |
| 10 | When the analysis is created | Nothing exists until Approve plan. Describe it opens the Conversation on the New analysis page; approval creates the analysis with its name and default parameters, links the documents and navigates to the Editor | Rejected or abandoned plans leave no Untitled analyses; "nothing is built until you approve" |
| 11 | Home Start here | This feature builds the panel, template-agnostic: "Nothing here yet. Create your first analysis or describe it to the Assistant." with New analysis and Describe it to the Assistant; shown when the Organization has no analyses | The panel is the entry of this feature; the drawn panel assumed one template |

Fixed without asking (repo or rule decides): Describe it needs `analyses.create` and an enabled, available Assistant, no new permission; inline questions come from a local tool, options are buttons, typed text is also an answer, the composer says "Waiting for your answer"; the composer shows Stop while the Assistant works, no typing mid-step; the created analysis takes the default period of the Set it up form and service line All; the person's message shows the attached document names; validations use a fixed question and check structure, not exact wording; each step's block lands as an unsaved change (pending row 114).

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/titration` | Documents store and endpoints; update of the analysis name; create an empty draft | `.agents/skills/backend/SKILL.md`, `services/titration/README.md`, `services/titration/Titration.Api/Analyses/AnalysesEndpoints.cs`, `services/titration/Titration.Application/Analyses/SetParameters/`, `docs/decisions/0017-transform-python-execution.md` (adapter pattern) |
| `services/mcp` | Document tools, update and create tools | `services/mcp/Titration/LibraryTools.cs`, `services/mcp/README.md`, `services/mcp/Titration.Mcp.Tests/` |
| `services/assistant` | Plan with steps, question tool, stop and continue, document reader | `services/assistant/README.md`, `services/assistant/src/conversation/tools/confirm-plan.ts`, `services/assistant/src/conversation/tools/README.md`, `services/assistant/src/conversation/confirmation.ts`, `services/assistant/src/conversation/send-turn/turn-runner.ts`, `services/assistant/src/conversation/send-turn/event-stream.ts`, `services/assistant/src/conversation/resume-turn/`, `services/assistant/src/conversation/infrastructure/delegate-tool.ts`, `services/assistant/.agent/agents/assistant.md`, `docs/decisions/0018-assistant-contract.md`, `docs/decisions/0020-assistant-skills-agents-and-client-tools.md` |
| `packages/ui` | Attach row; the `Plan` component wired for real | `.agents/skills/ui/SKILL.md`, `packages/ui/src/components/plan/plan.tsx`, `packages/ui/src/components/composer/composer.tsx`, `packages/ui/src/components/proposal/proposal.tsx` |
| `apps/web` | Describe it page, Plan card, question, block state, editable title, Home panel | `apps/web/src/pages/analyses/NewAnalysis.tsx`, `apps/web/src/pages/analyses/NewAnalysisList.tsx`, `apps/web/src/pages/analyses/SetItUpForm.tsx`, `apps/web/src/shell/AssistantConfirmation.tsx`, `apps/web/src/shell/AssistantComposer.tsx`, `apps/web/src/stores/assistant.ts`, `apps/web/src/stores/assistant.turns.ts`, `apps/web/src/pages/analyses/BlockList.tsx`, `apps/web/src/pages/analyses/AnalysisHead.tsx`, `apps/web/src/pages/home/HomeLanding.tsx` |
| `apphost` | Documents folder for titration | `.agents/skills/aspire-apphost/SKILL.md`, `apphost/apphost.cs` |
| Design | `docs/design/modules/02-analysis/brief.md` points 2 and 9, States; `docs/design/modules/01-home/brief.md` Start here; artboards `docs/design/mockups/analysis/Create-Describe.dc.html`, `Create-Blank.dc.html`, `Workbook-Task.dc.html`, `docs/design/mockups/home/Home-Empty.dc.html`; `docs/design/05-pending.md` rows 42, 114, 115, 119–123 | |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-documents` | Documents for the Assistant and the product: store, MCP tools, reader subagent, attach row | 4 |
| `02-plan-in-the-service` | The Plan with name, steps, gate, progress, questions, stop and continue in `services/assistant` | 4 |
| `03-describe-it` | Describe it on New analysis, approval creates the analysis, Home Start here | 3 |
| `04-plan-in-the-page` | The Plan card, the question, the page following the step, the editable title, states and vocabulary | 4 |

## Design gaps recorded

Rows 119–123 of `docs/design/05-pending.md` (committed on `feat/analysis-plans`): no Pause/Stop on the Plan, Stopped line and Continue (A13); nothing exists until Approve plan, the Conversation on New analysis, no Edit plan, superseded card (A4); editable title in the head; Start here template-agnostic (H3); Word and Excel documents and the documents list in the Conversation.

## Open questions

None. The briefing does not end with open questions.
