# An analysis beside the conversation

Slug: `analysis-artifact` · Created: 2026-11-24 · Branch: `feat/analysis-artifact` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-artifact`

## Request

`/analyze analysis-artifact`: the feature brief `docs/modules/02-analysis/analysis-artifact/brief.md` (roadmap row 2 of the MVP, issue #376). In the owner's words during the briefing: "this part is generative UI and it is among the most important; in the end we need the Assistant to write JS that has context and access to our library, and can also connect pieces of the backend"; "the engine must accept custom form fields, custom charts, absolutely everything, basically a code playground with connections to our backend".

## Understanding

A person asks a question and an analysis appears on the right of the conversation: a page the Assistant writes as real code, with React and our components, fed by calculations it also writes and that run on the hospital's data. The page is the analysis' own, layout and controls included; the product owns what surrounds it (the header, the date of the data, what is shown when a page cannot be shown) and everything underneath (the engine, the calculations, the data). Once written, everything runs without the Assistant: opening it, picking a value in one of its controls, refreshing. The analysis lives in its conversation as a draft until the Library exists.

## Scope

In:
- A page analysis kept by the service: a page and named calculations, beside the workbook's analyses
- Writing a calculation (one read query in SQL, or Python) and a page, refused when they must not be stored
- Asking for a calculation with parameter values, with its result kept and reused
- A frame that runs the page with no way out, the kit of components it is written with, and the list of that kit for the Assistant
- The Assistant making and changing an analysis with no Plan, and checking that its page renders
- The panel beside the conversation: header, data date, the page filling in, the row in the conversation, Close and coming back
- Controls in the page that ask for calculations with other values
- Changing the open analysis by asking, with what is new marked
- Source: the page and each calculation, read-only

Out:
- Save to Library, versions, History and Restore: `analysis-versions` (Save to Library and More are drawn disabled)
- Run again, the schedule and the list of runs: `analysis-runs-and-schedule`, which also deletes blocks, the workbook pages and their tables
- "Where does this come from?" on a number: `conversation-number-source`
- Answering from an installed playbook and Save as playbook: module 12
- Export PDF: module 03
- A row of choices drawn by the product: decided against
- Speed: pending row 225

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | How is the page written and shown, what is a calculation, how do results arrive, what happens to blocks? | Council, three rounds: ADR 0035 | The brief asked for an architecture decision first |
| 2 | Is the page a closed set of components or code? | Real JavaScript with React and our library; a playground | Owner's given: generative UI |
| 3 | What keeps Assistant-written code safe? | A sandboxed frame with no network and no session; the bridge is the only way to the backend | Safety must not depend on what the code contains |
| 4 | Can a calculation write to the data? | No: one read query only, checked when it is written; HFS runs SQL on a throwaway copy besides | Owner asked; cheap and independent of HFS |
| 5 | What becomes of an analysis that was not saved? | It lives in its conversation as a draft; the row reopens it; it is deleted with the conversation | "The context lives in the conversation" |
| 6 | Must a Plan be approved to make or change an analysis? | No. Plan only for large requests or when asked; a question for a real doubt | The demo showed nobody reads those prompts; a draft breaks nothing shared |
| 7 | Who decides when a Plan is needed? | The Assistant's judgement for size and doubt; code for confirming shared or irreversible actions | Owner asked for a recommendation and took it |
| 8 | Are the states nobody drew designed as screens? | No. Loading, not calculated and failed are states of the kit's components, as stories; the product draws only the fallback of a page that cannot be shown | A generated page cannot be drawn in advance |
| 9 | Is the row of choices the product's? | No. Controls are the page's; the kit offers them and a calculation declares its parameters | "We only provide options" |
| 10 | Where is a page checked and compiled? | Option C: checked and formatted when written (one pinned binary), compiled in the frame; no loop guard injected | Keeps "nothing invalid is stored" without a compiler in the service |
| 11 | How is a page kept from hanging the browser? | Loops and waiting written by hand are refused at the door and taught as clean code in the skill; a page that does not answer is marked and not run again | "Clean JavaScript never needs a do…while" |
| 12 | Are effect hooks of React taken away? | No | A playground; a page's own chart needs them; an effect loop does not freeze or leak |
| 13 | Do calculations run on the workbook's run tables? | No: a request and its result have a table of their own | Those tables are typed to blocks (found exploring the code) |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | The page kit `@helios/ui/page`, the generated `page-scope.v1.json`, the parts around a page | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, `packages/ui/scripts/chart-schema.mjs` |
| `apps/web` | The frame and its bridge, the panel in the conversation page, the store of a page's requests, the client tool, Source | `apps/web/README.md`, `apps/web/src/pages/conversation/ConversationPage.tsx`, `apps/web/src/stores/assistant*.ts`, `apps/web/Caddyfile` |
| `services/titration` | The page analysis model, the write door with Biome, calculation requests and their worker | `.agents/skills/backend/SKILL.md`, `services/titration/README.md`, `Titration.Infrastructure/CodeTools/`, `Titration.Application/Analyses/Runs/Execution/` |
| `services/mcp` | Six tools for a page analysis; the workbook's tools leave | `services/mcp/README.md`, `services/mcp/Titration/` |
| `services/assistant` | The skill `analysis-page`, no Plan by default, blocks removed, deleting a conversation deletes its analyses | `services/assistant/README.md`, `services/assistant/.agent/` |
| `.github/workflows/ci.yml` | A job `frame` for the browser suite, gated by its own filter; the pinned binary in setup | `.github/actions/setup/action.yml` |
| `docs/decisions`, `docs/design` | ADR 0035; Analysis brief v2; pending rows 256 to 261 (committed on the branch) | `docs/decisions/0035-analysis-as-a-page-written-by-the-assistant.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-page-frame` | The frame a page runs in, the kit it is written with, the parts around it | 4 |
| `02-analysis-model` | A page analysis kept by the service; the door that refuses what must not be stored | 3 |
| `03-calculation-runs` | Calculations run on request and keep their result | 2 |
| `04-assistant-authoring` | The Assistant makes an analysis, with no Plan and without blocks | 2 |
| `05-panel` | The analysis beside the conversation | 4 |
| `06-page-controls` | Controls in the page ask for what they need | 1 |
| `07-change-by-asking` | An analysis is changed by asking | 1 |
| `08-source` | Source | 1 |

The council's record is `council/2026-11-23-assistant-written-page.md`; the test data of the validations is in `fixtures/`.

## Design gaps recorded

Rows 256 to 261 of `docs/design/05-pending.md`: the artboards still draw a fixed row of choices (256); the states of the kit and the fallback were decided as behaviour, not drawn (257); "Edit" and "About" in `Artifact-Source` are not built (258); how long "New" stays (259); Save to Library and More disabled (260); no switch for planning by hand (261). The proposal canvas "Analysis · proposal 2026-11-23" was not folded in.

## Open questions

None. The briefing does not end with open questions.
