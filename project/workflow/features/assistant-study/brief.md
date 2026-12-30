# Study: what the Assistant did, from the week down to a step

Slug: `assistant-study` · Created: 2026-12-21 · Branch: `feat/assistant-study` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-study` · Slot: 3 · Pull request: https://github.com/HeliosSoftware/titration/pull/758 (draft) · Issue: #753

## Request

"We need a way to export the telemetry and audit of the Assistant: study the cycles of the agents, which tools they call, what they think. There are tools like LangSmith and Langfuse; see whether one is worth using or we build our own. We do not want everything those libraries bring, only to study this with an agent. The viewer is exposed only as admin; eventually, with roles, only we can reach those screens, and we have to design how the interface looks. It is a tool to improve and study what the pilot clients do."

## Understanding

Everything the Assistant does to answer a question is kept with its content for 90 days. A page named Study says what needs attention, by urgency, and goes from the week to a Conversation, to a question, to a step. An outside agent reads the same record through a read-only connector. One feature, one pull request.

## Scope

In: see `docs/modules/13-study/assistant-study/brief.md` in the worktree, "Scope".

Out: who may see the page (open until identity exists); usage of pages, health of installations (issue #102); evaluations and anything a model would have to judge; sending records to another product; anything from before the switch was on; pictures.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Use Langfuse, LangSmith or Phoenix, or build it | Build it in the product | The capture points exist; their extras are not needed; content stays in the installation; the screens are ours |
| 2 | Clinical content in the record | Recorded; no agreement needed in the pilot | A pilot; real auth comes later |
| 3 | Where pilots run | All on titration.heliossoftware.com | One installation, nothing shipped between installations |
| 4 | Access | Open to whoever reaches it until identity exists | No auth in the product yet |
| 5 | In the roadmap | Yes, as a feature, with its card on the product owner, In progress | "Nothing is built that is not here" |
| 6 | A Conversation the person deletes | The record stays until the period ends, marked | The discarded ones are the most worth studying |
| 7 | How long it is kept | 90 days, a setting of the installation | Covers the pilot and a month against another |
| 8 | Where it lives in the product | Its own entry "Study" and its own address, not Admin | There is no Admin page in the new design |
| 9 | What the entry screen leads with | Insights by urgency, then the week as a grid of squares | A person must see problems at a glance; charts first, raw text last |
| 10 | Urgency | Three levels: Urgent (the person got an error or nothing), Watch (a worse time), Note (it costs us) | Flags must not be flat |
| 11 | How insights are found | Fixed rules, never a model | Reliable, free, the same every time |
| 12 | Studying with an agent | A read-only connector (Model Context Protocol) at the installation's own address, for agents outside the product; it is not the Assistant's tool service | A study on a subscription instead of API tokens |
| 13 | One feature or several | One feature, one pull request | The product owner's decision |
| 14 | Words on the screens | Question, the person waited, the Assistant thinks; never turn, cycle, trace | "Turn" meant nothing to the reader |
| 15 | Motion | Every chart answers the pointer; a hover previews, a click pins | Asked for on every chart |

Settled by logic: the record and the connector live in the Assistant service; nothing from before the switch is rebuilt; pictures are never kept; the reads and the connector take no identity and read every Organization, each row naming its own; a request stores what it added, not the whole history; the range export is replaced by the connector, a Conversation keeps its export.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/` | Boards, design brief, decision record, roadmap | `.agents/skills/mockup-artboards/SKILL.md`, `docs/decisions/0018-assistant-contract.md` |
| `services/assistant` | The record, its job, the reads, the rules, the connector | `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`, `src/conversation/assistant-telemetry.ts`, `src/providers/` |
| `packages/ui` | Four charts the library lacks | `.agents/skills/ui/SKILL.md` |
| `apps/web` | The page and its three screens | `apps/web/src/shell/router.tsx`, `shell/entries.ts`, `services/assistant/` |
| `apphost`, `infra/compose`, `.github/workflows/release.yml` | The switch and the period | `.agents/skills/aspire-apphost/SKILL.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design-and-decisions` | The Study module exists in the design of the product: its three boards are in the canvas "Titration · conversation first" with the states the proposal did not draw, its design brief says what each screen is, a decision record says why this record may hold content, and the roadmap has its row.. | 2 |
| `02-record` | With the record on, every question a person asks leaves its whole path in the Assistant's database: each time the Assistant stopped to think with what it carried and what it thought, each tool it used with what it sent and what came back, for the Assistant and for every agent it hands work to. | 5 |
| `03-reading-and-export` | The record can be read from the outside in the three shapes the screens need: a period with its figures, its questions and its Conversations; one Conversation with how its context grew; one question step by step. | 4 |
| `04-insights` | The product notices by itself what deserves a look. | 2 |
| `05-screens` | A person opens Study from the menu, sees what needs attention this week by urgency, picks an insight and sees where it happened, opens a Conversation and sees how its context grew, opens a question and walks it step by step. | 4 |
| `06-connector` | An agent outside the product, such as Claude or ChatGPT, can be connected to the installation and read the same record the screens read: the insights of a period, the Conversations, one Conversation and one question with its content. | 2 |

## Design gaps recorded

None in `docs/design/05-pending.md`: the states the proposal did not draw (record off, empty, error, the lane of an agent) are drawn by ticket `01-design-and-decisions/01-boards-and-design-brief`. The approved proposal is kept in `/home/andres/Helios/titration/.claude/workflow/features/assistant-study/proposal/` and on the canvas https://claude.ai/artifact/XCrLE5ukat55U2jUJMnSqV until that ticket folds it in.

## Open questions

None. The briefing does not end with open questions.
