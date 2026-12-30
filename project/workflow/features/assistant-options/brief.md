# Options to choose from, inside the analysis

Slug: `assistant-options` · Created: 2026-12-14 · Branch: `feat/assistant-options` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-options`

## Request

`/analyze assistant-options`: the feature brief `docs/modules/02-analysis/assistant-options/brief.md`. An open question about an analysis gets options drawn with the person's data, to choose one or more, while the analysis stays unchanged; a precise request is done as asked, with no options.

## Understanding

A person who asks something open about the analysis on the right ("Show me how the services compare") sees, inside the analysis and in the place where the result will go, a block with two to six ways to show it, each drawn with their own data. They tick what they want and add it, or cancel. Nothing changes in the analysis until they add; what they add becomes the next version, one version however many they chose. A precise request is done as asked and never shows options.

The briefing changed the design of board A20: the options no longer take the place of the analysis and there is no "Back to the analysis". The person keeps the whole analysis above and below the block and can scroll it. Proposal boards, approved by the product owner on 2026-12-14: `/home/andres/Helios/titration/.claude/workflow/features/assistant-options/proposal/` (P1 options in place, P2 chosen, P3 cancelled, with their pictures and the script that drew them).

## Scope

In:
- The block of options inside the page of the analysis, at the place the Assistant names: label, heading, line, two columns of options, foot with Cancel, Add all and Add the N chosen, and the field for more, disabled
- The Assistant's way to offer options and wait, kept with the conversation and alive after a reload
- Each option checked on the server before the person sees it
- Add the N chosen, Add all, Cancel, and an answer in words
- What is added is the next version of the analysis, one version
- The composer's placeholder and line while options wait
- The rule in the Assistant's instructions: an open request gets options, a precise one is done as asked
- The design folded into the canvas sources, the module brief and the feature brief

Out:
- "None of these?" and More options working, and an option the data cannot support: `assistant-more-options` (the field and its button are drawn disabled here)
- Options that are not charts: `assistant-options-non-chart`
- Options that need a calculation the analysis does not have (pending row 325)
- The pill "You chose ..." and the list at the end of the turn: `conversation-turn-summary` (pending row 324); the answered line of today is used
- The orb in the top bar and the tag in the list of conversations while a choice waits: `assistant-question-waiting-mark`
- The rule and tag "New in version 2": `analysis-new-mark`
- The standard button restyle: `ui-standard-buttons`; today's `Button` of `@helios/ui` is used
- Boards A21 and A22 redrawn (pending row 323)
- A release

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | With which data may an option be drawn? | Only with calculations the analysis already has; the drawing may sort, subtract or group them | Product owner: a version changes whenever the page (any JavaScript, even a colour) or a calculation (any SQL) changes, never with data. Offering options writes neither, so it makes no version; choosing writes the page, and a calculation if needed, in one turn: one version |
| 2 | What does "Back to the analysis" do? | It does not exist. The options are shown inside the analysis, in the place where they will be injected, and the person keeps seeing the analysis when scrolling. A Cancel button chooses none | Product owner: leaving the analysis was confusing; the point of options is to see them where they go |
| 3 | What is ticked when the options arrive? | Nothing. With none ticked the primary button is disabled and reads "Add the chosen"; with one it reads "Add the 1 chosen" | Product owner chose it: the person chooses, not the Assistant |
| 4 | An answer typed while options wait ("the second one") | It is the answer, as with a question of the Assistant today: the block goes and the Assistant adds what it understood | Settled by logic, told to the product owner: the existing behaviour of a waiting question |
| 5 | How the choice shows in the conversation | With the answered line the product has today ("Answered: ...") | Settled by logic: the drawn pill and list belong to `conversation-turn-summary`, which is blocked (row 324) |
| 6 | How many options | 2 to 6, always two columns | Settled by logic |
| 7 | Panel closed or an earlier version open when options arrive | The panel opens on the latest version, Visual, and scrolls to the block | Settled by logic: ADR 0043 point 6, changes go on the latest |
| 8 | An option that cannot be drawn | It is not offered: each option is checked on the server before the person sees it, as every revision of a page is | Settled by logic: ADR 0035 point 7 |
| 9 | After a reload | The same options still wait in their place, nothing ticked | Brief: the options belong to the conversation |
| 10 | Cancel | Closes the wait; the block goes; the analysis is as it was, same version; to see options again the person asks again | Shown on P3 and approved |
| 11 | The filters of the page while options wait | They stay live; changing one redraws the options with it | Shown with P1 and approved: the options are blocks of the same page |
| 12 | Source, Save to Library, Export while options wait | They act on the analysis without the options | Settled by logic: the options are not part of any version |
| 13 | The foot line "Drawn with your data, Q3 2026. ..." | "Drawn with your data. Hover a chart to read its values." | Settled by logic: the period is a choice inside the page that the product cannot name in general; stale copy is never shipped (row 326, added by ticket `01-design-fold/02`) |
| 14 | The check that guards the precise case | A text check that the rule is in the Assistant's knowledge files and a scripted-model test | The repo has no live-model evals; none is invented here |
| 15 | Taking the feature | Board card only (already In progress with andyguz17); the roadmap moves in this feature's pull request | AGENTS.md rule 21 |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design` , `docs/modules/02-analysis` | Board A20 redrawn, two boards added, rule of block 6, briefs, pending rows | `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/mockups/conversation-first/gen/after_demo/block6.py` |
| `services/assistant` | The tool that offers options, the new kind of wait, its answer, the check of each option, the rule in the instructions | `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`, `services/assistant/src/conversation/tools/README.md`, `docs/decisions/0018-*.md` |
| `packages/ui` | The block of options and one option | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` |
| `apps/web` | The frame draws the block inside the page; panel, composer, store and contract | `apps/web/README.md` ("Conversation pages", "Artifact frame", "Client tools"), `apps/web/src/pages/conversation/ReportFigure.tsx` |

Not touched: `services/titration` and `services/mcp` (offering writes nothing; choosing uses the write tools that exist), `apphost`.

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design-fold` | The boards and the briefs say what was decided | 2 |
| `02-offer-and-wait` | The Assistant offers checked options and the turn waits for the choice, across a reload | 3 |
| `03-options-in-the-page` | The block inside the analysis: tick, count, add, cancel | 3 |
| `04-choose-and-precise` | Choosing makes the next version; a precise request is done as asked | 1 |

## Design gaps recorded

Rows 323, 324 and 325 of `docs/design/05-pending.md` (commit `879cc5d5` on `feat/assistant-options`). Row 326 (the foot line without the period) is added by ticket `01-design-fold/02-briefs-and-pending`.

## Open questions

None. The briefing does not end with open questions.
