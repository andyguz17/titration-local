# Analysis assistant

Slug: `analysis-assistant` · Created: 2026-10-24 · Branch: `feat/analysis-assistant` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`

## Request

`/analyze analysis-assistant`: the feature brief `docs/modules/02-analysis/analysis-assistant/brief.md`, reoriented by the person (translated): "This branch has an ADR block that was misread the first time: the idea was to advance the agent little by little, building the functionality first and the agents after. Most of Analysis is in place, so we can move on with the Assistant: knowledge of how to use the application, context of the page in view, loading skills. Most of the work is skills, MCP tools where needed, and client tools, which is the hard part. Not a hyper-complicated agent: the Assistant only orchestrates, invokes subagents or loads skills for delegated tasks, so the context window stays small. Analysis is the place to start: the Assistant helps create blocks, computes, charts, queries, explanations, understanding of the application. Everything a person can do in the application today, the Assistant can do too, through a client tool or an MCP tool; the MCP is a wrapper over the OpenAPI of Titration and of HFS, segregated per service; identity and roles come later. Happy paths: the Assistant takes the person from creating an analysis to running blocks and runs, and can always navigate and explain the screen. Prompts, skills and everything else must be organized so people can read and change the workflows easily. Clean architecture, clean patterns, no complications."

## Understanding

Today the Assistant dock answers questions, but it does not know which analysis the person is looking at, has no tool that touches Titration, no skill, no subagent and no way to act in the page. When this is done, pressing Ask on an analysis opens the Conversation on that analysis; the Assistant explains the page and its buttons, creates an analysis from Home or the library, writes SQL, compute, chart and commentary blocks in the Editor (as unsaved changes, like a hand edit), runs a block or the analysis, saves, restores, publishes or deprecates, always after stating its plan in one sentence and getting one yes. Every action leaves a visible line in the Conversation. The agent stays small: a short orchestrator prompt, page guides and task skills loaded on demand, subagents declared in files with their own model and tools, Titration and HFS tools behind an MCP server that the model discovers by search instead of carrying all of them. Nothing happens under the table.

## Scope

In:
- The Assistant knows the page on every turn: kind, label and the analysis it shows; the composer chip reads "On Pending by weekday · Editor"; a page guide skill per page kind loads by itself; task skills load on demand; `/capabilities` lists skills, agents and tools.
- Subagents declared in Markdown files with frontmatter (model, skills, tools, discoverable tools), exposed to the orchestrator as `delegate_<name>` tools; their progress shows in the Conversation.
- Tool definitions are not all in context: each agent carries a fixed set, discovers the rest with `search_tools`, and the system prompt and tools are cached between model calls.
- `services/mcp` exposes real, typed tools over the HTTP APIs of Titration (library, blocks, runs, views, versions, clinical draft) and HFS (read only: run SQL, list and read ViewDefinitions), segregated per service, identity headers forwarded as received, every call logged.
- Client tools: the web declares per turn the tools the current page offers; the turn pauses on a client tool call or a confirmation and resumes when the page answers; Shell tools describe the page and navigate; Analysis tools read the analysis on screen, select a block, write block code as unsaved changes, open a segment, run a block or the analysis.
- Confirmation: for any change the Assistant states the plan of the whole request in one sentence, once, and waits for Accept or Reject in the Conversation (a typed yes or no counts); reading, explaining and navigating need none.
- Happy path from Home to Runs: create an analysis, write blocks with the block-author subagent, run, fix a failed block, save a version, restore, publish, deprecate; a commentary written by the Assistant is a clinical draft; after creating an analysis the Conversation offers block 2.
- Ask in the head and Ask to add open the Conversation on the analysis; All conversations lists "On this analysis".
- ADR 0018 amended (context, client tools, confirmation, resume), ADR 0020 written (Assistant architecture), the scripted sample commands retired.

Out:
- Context documents and `search_context`, Ask about a selection (⌘I) and the ✦ N marker, the Fix with assistant button, Describe it with a Plan, `compare_runs` and `drill`, schedule changes, `propose_measure`, Report and Explore integrations: `analysis-assistant-part-2` and the features that own them (decision 1).
- Identity, authentication and per-role tool limits in the MCP: post-MVP issue (decision 2).
- Prompts, skills or agents edited per Organization or person: later, over the same file layout (decision 4).
- Proposal cards with a preview run per block change: replaced by the one-plan confirmation (decisions 5 and 7).

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Scope: the whole module brief, or the Assistant over what the application has today? | Part 1 is the complete Assistant over everything Analysis already has; only what the application lacks moves to `analysis-assistant-part-2` | Build the agent on real functionality, not on functionality that does not exist; nothing is cut for length |
| 2 | Where do the tools live and how does identity reach them? | `services/mcp` wraps the HTTP APIs of Titration and HFS, one group per service, named `titration_*` and `hfs_*`; HFS read only; the identity headers are forwarded as received, no permission logic; only what Analysis needs | Segregation per service lets permissions be added later without rework; identity is post-MVP |
| 3 | How do client tools work? | Pause and resume: the web declares the page's tools per turn, the turn pauses on `tool.client` and resumes through an endpoint when the page answers; Shell tools are always there, page tools appear when the page mounts, even within the same turn after navigating | The server never waits on a tab; the pattern of Vercel's client tools and Strands interrupts; one mechanism for every module |
| 4 | How are prompts, skills and subagents organized? | Markdown files in `services/assistant/.agent`: `agents/<name>.md` with frontmatter, `skills/<name>/SKILL.md`; the page guide of the current page loads by itself, the rest on demand; the repository is the storage; a stable id per file so an Organization override can shadow it later | Reviewable by pull request, shipped with the image, readable by people; no database before there is a working workflow |
| 5 | What happens when the Assistant changes a block? | Exactly what happens when the person does: the code is written in the Editor as unsaved changes; nothing reaches the server until Save version. Creating an analysis or a block, running, saving, publishing happen through the same calls the page makes | The Assistant has the person's experience; no second behaviour, nothing hidden |
| 6 | Which confirmations and which models? | Any change is confirmed first; reading, explaining and navigating are not. Model per agent in its file: orchestrator and block author on Sonnet 5.5, page explainer on Haiku 5.5 | Common sense instead of a table; cheap models for simple tasks |
| 7 | Confirmation per step or per request? | One plan per request, one confirmation, steps reported in the Conversation, stop at the first failure | Ten confirmations for one happy path break the flow |
| 8 | One tool per operation or three generic discovery tools? | Real typed tools (generated client from OpenAPI where one exists), deferred loading with `search_tools`, a fixed set per agent, prompt caching | Typed input validated before the call, one hop per action, one tool per catalog action for logs and future permissions; the mechanism scales to thousands of generated tools |

Given, not asked: policies follow the person's experience (create, run, add a block: done after the plan is confirmed; approve a clinical draft: never the Assistant's); every tool call is logged with Organization, user, conversation, turn and tool, no PHI; vocabulary from AGENTS.md rule 9 (Assistant, Conversation, never chat); the validator checks events and state, never the wording of an answer.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/assistant` | Page context, skills and agents from files, deferred tools, client-tool pause and resume, confirmation, MCP per turn, prompt caching, sample commands retired | `services/assistant/README.md`, `src/conversation/infrastructure/harness-agent-factory.ts`, `src/conversation/assistant-harness.ts`, `src/conversation/tools/README.md`, `docs/decisions/0010-strands-harness-for-the-assistant.md`, `docs/decisions/0018-assistant-contract.md`, `.agents/skills/backend/SKILL.md` |
| `services/mcp` | Titration and HFS tool groups over HTTP, header forwarding, logs | `services/mcp/README.md`, `services/mcp/Program.cs`, `services/titration/README.md`, `docs/decisions/0015-openapi-contract-titration-web.md`, `docs/decisions/0005-cqrs-and-clean-boundaries.md` |
| `services/titration` | Add block with clinical draft provenance | `services/titration/Titration.Application/Analyses/AddBlock/`, `Titration.Api/Analyses/AnalysesEndpoints.cs` |
| `apps/web` | Page kinds and labels, client-tool registry, resume, confirmation card, action lines, Shell and Analysis client tools, Ask entry points, On this analysis | `apps/web/README.md`, `src/shell/AssistantDock.tsx`, `src/shell/AssistantComposer.tsx`, `src/shell/currentPage.ts`, `src/shell/pageKind.ts`, `src/services/assistant/assistant.contract.ts`, `src/stores/assistant.turns.ts`, `src/stores/analyses.ts`, `src/pages/analyses/AnalysisHead.tsx`, `.agents/skills/ui/SKILL.md` |
| `packages/ui` | Only if a confirmation card or action line needs an export that `Proposal*` and `WorkingLine` do not give | `packages/ui/src/index.ts`, `packages/ui/src/proposal/proposal.tsx` |
| `apphost` | MCP references titration and hfs; assistant gets the MCP URL; sample-commands flag removed | `apphost/apphost.cs`, `apphost/README.md`, `.agents/skills/aspire-apphost/SKILL.md` |
| `docs/decisions` | ADR 0018 amended, ADR 0020 written, ADR 0016 superseded in part | `docs/decisions/README.md`, `0016-product-first-assistant-deferral.md`, `0018-assistant-contract.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-agent-knowledge` | The Assistant knows where it is and what Titration is: page context every turn, skills by page and on demand, agents from files, deferred tools, caching, samples retired | 7 |
| `02-mcp-tools` | The MCP wraps Titration and HFS, segregated; the Assistant answers from Home with real data | 6 |
| `03-client-tools-and-confirmations` | Pause and resume for client tools and confirmations; Shell tools describe and navigate; ADRs | 5 |
| `04-assistant-in-analysis` | Happy path from Home to Runs: create, write blocks, run, fix, save, restore, publish, deprecate from the Conversation | 7 |

## Design gaps recorded

Rows 114 to 118 of `docs/design/05-pending.md`; row 104 closed. Rewritten feature brief `docs/modules/02-analysis/analysis-assistant/brief.md` (status planned) and new `docs/modules/02-analysis/analysis-assistant-part-2/brief.md` with its row in the module README. All committed on `feat/analysis-assistant` as the branch's first commit.

## Open questions

None. The briefing does not end with open questions.
