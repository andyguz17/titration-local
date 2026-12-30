# More options, asked for in a sentence

Slug: `assistant-more-options` · Created: 2026-12-14 · Branch: `feat/assistant-more-options` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-more-options`

## Request

`docs/modules/02-analysis/assistant-more-options/brief.md` (feature brief, module 02-analysis). The person asked for the analysis to open with a plain explanation of the feature and for few, simple questions.

## Understanding

When the Assistant offers ways to show something and none convinces, the person writes one sentence under the options ("show how it changes over the weeks") and presses "More options". New options arrive as a new page of the same block, drawn with the person's data; the earlier ones stay one page back with their ticks. The Assistant may calculate what the analysis did not have yet, never repeats an option, and shows an option the data cannot support as not possible with the reason, without a drawing. Nothing changes in the analysis until the person adds.

## Scope

In:
- The field and "More options" enabled, under the foot of the options
- A later set of options as a new page of the same block, with page dots under the options
- The line that names what is chosen across pages, and buttons whose counts say what will be added
- Options that bring calculations the analysis lacks; the chosen ones keep them
- An option that is not possible: faded, cannot be ticked, with its reason, no drawing
- Never a repeat inside one choice, checked by the service
- The line in the conversation and the Assistant's answer
- Board A21 redrawn in place with the pages, and a second board for the first page

Out:
- The group of options, ticking, Cancel and what follows a choice: shipped by `assistant-options`
- Options that are not charts (A22): `assistant-options-non-chart`
- A way to ask for a missing field from the option (a task): `tasks-from-conversation`
- The restyle of the line "More options asked": `conversation-turn-summary`
- Permission-limited states (pending row 234)

## Decisions from the briefing

Asked to the person (1 to 4) and settled by logic by the analyst and told to the person (5 to 13).

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | May the Assistant calculate something new to draw an option? | Yes. An option may bring calculations the analysis lacks; they run on the person's data to draw it and only the chosen ones are kept. | "It should be able to show new things depending on the request, it should not be blocked." Closes pending row 325. |
| 2 | What happens to the earlier options when new ones arrive? | They stay reachable and their ticks can be changed. | A wrong tick must be fixable without Cancel. |
| 3 | How are earlier and later options shown? | One set per page of the same block, with page dots centred under the options: the current page is a long accent pill, the others small grey dots; the pill stretches to the next dot when the page changes. A page changes by pressing a dot or by sliding the options sideways. No arrows. The grey line with a chevron of the old board is dropped. | The person rejected arrows and a labelled pager as not part of the block; dots at the foot of the options read as a carousel. Proposal boards approved 2026-12-14. |
| 4 | What does the middle button add? | The options in view that can be drawn, plus everything chosen on other pages. Its label says so: "Add these 3 + 2 chosen". With nothing chosen elsewhere: "Add these 3". With one page only it stays "Add all". | "The button keeps the count and adds without lying." Nothing the person chose is lost. |
| 5 | Nothing written in the field | "More options" is disabled until the field has text other than spaces. | The placeholder asks to say what to try. |
| 6 | While the new options are drawn | The new page shows at once, its dot current, with the loader of the panel in the place of the options; Cancel, both add buttons, the field and "More options" are disabled; the dots still work. | No new loader is invented (pending row raised). |
| 7 | A second and a third request | Each adds a page and a dot. The field keeps the last sentence sent. | Follows from decision 3. |
| 8 | Nothing new to offer; every new option not possible | With nothing new the Assistant says so in the conversation and no page is added. A set whose options are all not possible is still shown, with the reasons. | Never a dead end, never invented. |
| 9 | More options could not be drawn | The line the product has for an answer that was not taken shows; the pages are as before the request and everything is enabled again. | Existing behaviour of the block. |
| 10 | The line in the conversation | "More options asked: “the sentence”", in the form of today's answered line. | Pending row 324 covers its restyle. |
| 11 | An option that is not possible | Never ticked, never counted, never added, by either add button. "Data" in its reason is plain text. | Feature brief; the task is another feature. |
| 12 | Who checks that nothing repeats | The service: a new option with the name or the drawing of one already shown in the choice is refused before the person sees it. | Feature brief, planning notes. |
| 13 | Reloading the page | The pages come back; what is ticked is what was ticked at the last request for more (ticks made after it are lost, as today). | The ticks travel with each request. |

## The contract of a choice

What crosses the boundary between the Assistant service and the web, in the words every ticket uses:

- A waiting turn of kind `options` carries `waitingFor.sets`: an ordered list, the first set first. Each set has `asked` (the sentence that asked for it; `null` for the first), `question`, `lede` and `options`. It replaces the flat `question`, `lede` and `options` of today (nothing stored is kept across deploys).
- `waitingFor.chosen`: the ids ticked when the last request for more was sent; empty before the first request.
- An option that is not possible has `notPossible` (the reason, plain words) and nothing to draw.
- Option ids are unique inside the choice.
- Resuming the turn takes one of: the chosen ids, cancelled, typed words (all three as today), or `more` with `sentence` and `chosen`. After `more` the turn is `waiting` again on the same choice with one more set, or, when the Assistant has nothing new, with the same sets and an answer that says so.
- Asking for more makes no version.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design/mockups/conversation-first` | A21 redrawn, one new board, styles | `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md` |
| `packages/ui` (`src/components/options/`) | pages, dots, chosen line, counts, the option that is not possible | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` |
| `apps/web` (`src/artifact-frame/`, `src/stores/assistant*.ts`, `src/services/assistant/assistant.contract.ts`, `src/pages/conversation/`, `src/shell/AssistantOfferAnswers.tsx`) | the request for more, the sets, the ticks, the line in the conversation | `.agents/skills/ui/SKILL.md`, `apps/web/README.md` |
| `services/assistant` (`src/conversation/tools/offer-options.ts`, `infrastructure/offer-check.ts`, `resume-turn/`, `send-turn/turn-recorder.ts`, `.agent/`) | more in the same choice, calculations of an option, not possible, no repeat | `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`, ADR 0045 |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design-fold` | The canvas and the briefs show the approved design | 1 |
| `02-ask-for-more` | A sentence brings a new page of options in the same choice | 4 |
| `03-new-calculations` | Options are drawn with calculations the analysis lacked; the chosen ones keep them | 2 |
| `04-not-possible-and-no-repeat` | What the data cannot support is said, and nothing repeats | 3 |

## Design gaps recorded

Rows 327 to 329 of `docs/design/05-pending.md` (the loader of a page of options being drawn; "Data" in the reason and a way to ask for the field; the line "More options asked" until `conversation-turn-summary`). Row 325 closed by decision 1; row 323 narrowed to A22.

Proposal: `/home/andres/Helios/titration/.claude/workflow/features/assistant-more-options/proposal/` (`build.py`, `project/M1-Pages-New.dc.html`, `project/M2-Pages-First.dc.html`, and the pictures `M1-Pages-New.png`, `M2-Pages-First.png`). `M3-One-List` is the rejected alternative. Proposal canvas to delete after epic 01: "Analysis · proposal 2026-12-14 · more options", https://claude.ai/artifact/S9EBJ8AovkvgKpkiwfVP7u (slug cb9a899f-2dfb-4db2-88ed-447df22679e8). The approved boards still read "Add these 3" and "Add these 4" on the middle button; decision 4 came after them and wins.

## Open questions

None. The briefing does not end with open questions.
