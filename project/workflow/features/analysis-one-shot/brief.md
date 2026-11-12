# Analysis one shot

Slug: `analysis-one-shot` · Created: 2026-10-27 · Branch: `feat/analysis-one-shot` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-one-shot`

## Request

(Translated from Spanish, condensed; the original was a spoken-style brief.)

We need to work on the Analysis module's assistant performance before new features. The functionality is good and the tools work as expected; what needs tuning is prompts, skills and knowledge in general. First stage: hand the tool, as it is, to a human validator who is a TPAD expert. We probably do not want templates yet: the application never explains how templates are created, the seeded one is not validated. The workflow we want: data already loaded into HFS through our local tool; locally there are no folders, no earlier analyses, no reports, a clean application except for the data in HFS. The expert creates a new analysis, most likely for TPAD, and tries to do it in one shot through "Describe it to the Assistant". The Assistant must be smart enough to make a valid plan; today it needs a lot of guidance, the first chart almost always fails because it is generic, and it produces many blocks that are out of the Document. The goal is a great first experience: after describing it, something functional is already running: blocks with valuable queries, no performance problems (not thousands of rows), charts that work, and above all an initial run. Today it creates blocks but shows nothing because none ran. The result of "Describe it" for a new analysis is a set of validated, functional blocks and an initial Document. We do not want to overwhelm the main orchestrator with text; we fit into our current method of skills and knowledge sources. Feedback wanted: we will handle different analysis types and the agent should have expertise per type, probably skills or subagents, TPAD first; general knowledge for context and insights, no hard rules, no biased assistant, nothing hardcoded or opinionated; the architecture must be ready for more types later. Nothing about the validator goes into the repo. We want a simple, catching first experience. Later clarifications: no hardcoded workflows; a button like Describe it may carry context, but the Assistant must understand the request, not follow a script; the orchestrator stays generic, specific knowledge is loaded when it applies, with a good balance; organize the skills so a person can audit them; a template every skill follows.

## Understanding

A person opens a clean installation, goes to New analysis, writes what they want in plain words and approves one Plan. Without further help, the Assistant builds blocks that run against the real data, keeps results small and useful, draws charts that render, puts the right blocks in the Document, saves version 0.1 and runs the analysis once, then reports in one line what it did, read from the data. When the request is about a known kind of analysis (tests pending at discharge first), the Assistant knows what usually matters in that kind and lets it inform the Plan without imposing it. Its knowledge is a set of Markdown skills a person can audit: sorted into four kinds, indexed, and all written to one template. No template or sample analysis is seeded; the New analysis page shows only the two honest ways to start.

## Scope

In:
- Skills reorganized into four folders (`pages`, `blocks`, `product`, `analysis-types`), an index and a contribution README in the knowledge root, a skill template, and the fourteen existing skills rewritten to it.
- A fresh Organization has no templates and no sample analyses; New analysis lists templates from the service and hides the group when there are none; Describe it comes first. The Northgate analyses sample is a development option, off by default.
- Every block the Assistant writes or changes is run and has a result before it is reported, everywhere. The block author verifies every view, column and output against the real data and never invents one; results are sized for reading; a chart names an output that exists.
- A bounded fix chain: a block gets at most three runs per step (first run, one fix, a second fix on a stronger model); then the Plan pauses with a plain-language question with a recommendation and options. Infrastructure failures are not retried; the Plan stops with Continue.
- An `analysis-types` skill for tests pending at discharge, loaded when the request is about that, and passed to the block author as context.
- Describe it: the Plan ends with "Save version 0.1 and run the analysis"; approving it yields an analysis with every block run, History 1, Runs 1, blocks in the Document, and a closing line with the real checklist.

Out:
- Creating templates (Save as template) and their storage model: GitHub issue #56.
- Context documents kept per analysis and searched later, "Documents it uses N": feature `analysis-assistant-part-2`.
- Per-Organization or per-person edits of skills (ADR 0020 defers them).
- Any eval harness, metric or judge model for the Assistant's behaviour.
- Changes to Start from the data.
- The uncommitted local API key in `apphost/apphost.cs`: stays local, never committed.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Knowledge per analysis type: skill, subagent or orchestrator prompt? | A skill per type under `analysis-types/`, loaded by the orchestrator when the request matches and passed to the block author as context. | Same knowledge serves planning and code without an extra model hop; no "expert agent" that imposes an analysis; a new type is one file, no code. |
| 2 | How are skills organized and audited? | Four folders by kind (`pages`, `blocks`, `product`, `analysis-types`); an index in the knowledge root with each skill, its kind, when it loads and who uses it; a README on how to contribute; one template every skill follows; the fourteen existing skills rewritten to it. | Hundreds of mixed skills cannot be audited by a person; a template helps the model read them alike. |
| 3 | Templates and seeded sample on a clean installation? | Do not hide and do not lie. No template is seeded; the Templates group of New analysis is absent until one exists; no Save as template is built now (issue #56 plans templates). The Northgate sample analyses become a development option, off by default. | The seeded template was never validated; a clean installation must be clean; our own validations still need the sample. |
| 4 | Where would Save as template live? | Deferred to issue #56 (briefing sketch: next to Publish in the analysis head, from the last saved version). | Templates need their own brainstorming. |
| 5 | What does "done" mean for a Plan step and for the Plan? | A step is done when its block ran ok on the real data and its result makes sense for the request. The Describe it Plan ends with "Save version 0.1 and run the analysis" as an explicit step. | Today a step is done when code is written; the person lands on "Not run yet". Unsaved code lives only in the open page; a saved first version survives leaving. Approving the Plan covers the save because the step is written on the card. |
| 6 | What happens when a block cannot be fixed, and how many tries? | Per block and step: run, fix, second fix on the stronger model (Opus); then `ask_person` in plain words with a recommendation and options (continue without it, stop, try the alternative). Infrastructure failures (data source unavailable, timeout) are not retried; the Plan stops with "The data source is not answering right now" and Continue. An empty or oversized result is a signal to adjust the query within the same attempts. | Failures are the model's own mistakes, so the answer is a better model, not a question; the person cannot fix SQL; no infinite loops; rare edge case, not the normal flow. |
| 7 | How do we check it works? | The Assistant's closing line reports the real checklist read from the data ("5 blocks, 5 ran ok · version 0.1 saved · 1 run · 4 in the Document"); manual validation compares it with the Editor. No eval harness. | The checklist is deterministic and Titration already knows it; clinical correctness is the expert's job; a bad run is redone in a new Conversation. |
| 8 | Does "run before reporting" apply beyond Describe it? | Yes, one global quality rule: whatever the Assistant writes or changes is run and has a result before it is delivered, unsaved. Saving stays the person's call, except in Describe it where the Plan names the save as its last step. | A broken chart is not a delivery; saving over a person's existing work without asking is a different matter. |
| 9 | Source of the TPAD knowledge? | Public literature researched during this analysis (`research/tests-pending-at-discharge.md`), the repo's TPAD reference and the views that exist. No "validated by" field yet. | Who validates clinical knowledge is not decided; recordings from training will refine the skill later. |
| 10 | Models? | Orchestrator and block author stay on Sonnet; Opus only for the second fix. | Cost; the stronger model is for the rare case. |
| 11 | Documents attached in Describe it? | They are read when drafting the Plan, linked to the analysis, and what was learned travels into every delegated step. Searching them later is part-2. | Keeps the one-shot informed by what the person provided. |
| 12 | Never invent | A standing rule in the block author's knowledge: never invent columns, views, values or results; verify against what exists before delivering. | Most failures are invented names. |
| 13 | Generic orchestrator | The orchestrator and the block skills are generic and serve any request; analysis-type skills inform ("what usually matters") and never prescribe steps or blocks. The template enforces the split by kind. | No biased assistant; balance between global and specific knowledge. |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `services/assistant/.agent` | Agents and skills: folders, template, index, rewritten content, TPAD skill | `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`, `services/assistant/README.md` (Agents), `services/assistant/src/conversation/infrastructure/agent-knowledge-files.spec.ts` |
| `services/assistant/src/conversation` | Skill loading from folders, delegation with a model override, bounded attempts, plan rules | `.agents/skills/backend/SKILL.md`, `services/assistant/src/conversation/infrastructure/skill-library.ts`, `delegate-tool.ts`, `plan.ts`, `tools/README.md` |
| `services/titration` | Templates listed from the service (none), sample analyses behind the seed option | `.agents/skills/backend/SKILL.md`, `services/titration/README.md` (Analyses, migrations, `ProductDatabase__SeedSamples`) |
| `apphost` | `Titration:SeedSamples` option mirrored like `Assistant:Enabled` | `.agents/skills/aspire-apphost/SKILL.md`, `apphost/README.md` |
| `apps/web` | New analysis without the Templates group; templates from the API | `.agents/skills/ui/SKILL.md`, `docs/design/modules/02-analysis/brief.md` point 2, `apps/web/src/pages/analyses/NewAnalysis*.tsx`, `new-analysis.ts` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-knowledge-library` | Skills in four folders, index, template, README; the fourteen rewritten | 3 |
| `02-honest-start` | No templates, no sample by default; New analysis with two ways to start | 3 |
| `03-blocks-that-run` | Every written block runs and has a result; grounded block author; bounded fix chain | 3 |
| `04-one-shot-describe` | TPAD knowledge when it applies; Describe it ends saved and run | 2 |

## Design gaps recorded

Rows 133 to 137 of `docs/design/05-pending.md`: Organization-made templates versus "maintained by Titration" (issue #56); a step is done when its block ran and the plain-language question replaces the bare stop; Approve plan in Describe it also saves version 0.1; knowledge by analysis type as skills with a generic orchestrator; sample analyses off by default.

## Open questions

None. The briefing does not end with open questions.
