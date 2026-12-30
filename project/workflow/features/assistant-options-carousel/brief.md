# The options in the conversation, one large and all of them small

Slug: `assistant-options-carousel` · Created: 2026-12-21 · Branch: `feat/assistant-options-carousel` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-options-carousel`

## Request

`docs/modules/02-analysis/assistant-options-carousel/brief.md`, the feature brief written on 2026-12-21 from issue #723 ("Show the Assistant's options as a carousel in the conversation, never as a 2x2 grid (design first)") after the design was approved by the product owner on a proposal canvas and folded into the canvas as version 94 (commit 80c6010a8 on this branch).

## Understanding

When the Assistant offers several ways to show something, the person chooses in the conversation, in the Assistant's question box: one option large, every option small under it, an eye that draws the option at full size in the analysis where it would go, and more options asked by writing in the composer. The analysis is not touched while the options wait. The block inside the analysis, its two columns, its pages and dots and its own field for more options are removed.

## Scope

In:
- The parts in `@helios/ui` and the box in the conversation, with ticks kept in the browser per choice
- Each option drawn alone and following the choices of the analysis
- The option at full size in the analysis
- More options through the composer, with the ticks, as one growing choice
- The check of an offer with no block in the page; what the Assistant is told about where options are shown
- Removal of everything that drew the options inside the analysis, and of the answer "more"
- The earlier briefs, ADR 0045, the pictures

Out:
- When the Assistant offers options, and its words: its judgement
- Previews of an answer: unchanged
- A conversation column narrower than the boards (pending row 371)
- The orb in the top bar and the mark in the list of conversations while the box waits

## Decisions from the briefing

The design questions were settled with the product owner on the proposal canvas (module brief, Decision log v18). The briefing of `/analyze` had no question for the person; these were settled by logic from the exploration and reported to them, who agreed to the structure.

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | A message typed while options wait loses the ticks today and starts a new choice | The ticks travel with the message and the choice continues, as the request for more did | The design says what was ticked is kept |
| 2 | Ticks survive a reload only up to the last request for more | They are kept in the browser, per choice | The design says they survive a reload; no new storage on the server for something that is not an answer yet |
| 3 | A drawing alone in the conversation does not follow the choices of the analysis today | Options follow them; previews stay as they are | The design says the filters redraw the options |
| 4 | The check before an offer is shown depends on the block in the page | Each option is checked drawn alone; the place stays, for adding and for the full size | Every option is checked before the person sees it |
| 5 | `QuestionBox` cannot hold content that is not rows of answers | `question-box` exposes its frame and head; nothing is copied | One box for every question of the Assistant |
| 6 | Is what the person typed a choice or a request for more? | The Assistant decides; its guidance and ADR 0045 say what each means | Its judgement is not scripted |
| 7 | When does the work line read "Drawing more options"? | From the moment the Assistant is preparing more options of the same choice; before that the usual work line | The product cannot know what the words meant before the Assistant decides, and must not say something untrue |
| 8 | The answer "more" and the line "More options asked" | Removed with the field | Nothing sends it; rule 20 keeps no path nobody uses |
| 9 | Does the panel still open when options arrive? | Yes, on the latest version, Visual, as today; nothing scrolls | An option is drawn with the page of its analysis |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | The large option gains the eye; new small drawing, row and box; `question-box` exposes its frame; `OptionsOffer`, `OptionsDots`, `ChosenLine` leave | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md`, ADR 0012 |
| `apps/web` | The box in the conversation, options drawn alone, the full size, the composer, the store of ticks; the block and its messages leave the artifact frame | `.agents/skills/ui/SKILL.md`, `docs/modules/02-analysis/assistant-options-carousel/brief.md` |
| `services/assistant` | Typed words continue the choice with the ticks; the check with no block; the tool description and guidance; the answer "more" leaves | `.agents/skills/backend/SKILL.md`, ADR 0045, ADR 0020 |
| `docs` | Earlier briefs, ADR 0045, pictures, the feature brief | `.agents/skills/design-brief/SKILL.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-box-parts` | The parts of the box in `@helios/ui` | 2 |
| `02-options-in-conversation` | The options are chosen in the conversation and the analysis has no block | 4 |
| `03-full-size` | The eye draws the option in view in the analysis | 1 |
| `04-more-options` | More options asked in the composer, one growing choice | 2 |
| `05-documents` | The documents say what is built | 1 |

## Design gaps recorded

Row 371 of `docs/design/05-pending.md` (the box in a conversation column narrower than the boards), added with the design fold.

## Notes for the orchestrator

- The design fold is already on the branch (boards, briefs, roadmap row, canvas version 94 published, proposal canvas deleted). There is no design epic.
- Live validators: at most two at a time; probe the Assistant with one real turn before launching them, and load the sample through HIE first.
- Build `packages/ui` before the validation phase: the web serves its `dist`.
- The pull request closes #723 (`Closes #723` under Links) and its card is already In progress for andyguz17.

## Open questions

None. The briefing does not end with open questions.
