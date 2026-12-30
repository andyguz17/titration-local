# The eye of a preview travels, and the colours of what is new

Slug: `preview-eye-travel` · Created: 2026-12-22 · Branch: `feat/preview-eye-travel` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/preview-eye-travel`

## Request

GitHub issue 776: "The eye of a preview shows the part on the page at once: it should travel there as Add to analysis does." During the briefing the owner widened it, on a proposal canvas, to the colours and the motion of everything that shows what is new. On the same day the owner joined issue 778 to this feature: "Adding the chosen options to the analysis shows no work under way and does not take the page to them". One pull request closes both: `Closes #776` and `Closes #778`.

## Understanding

Pressing the eye of a preview makes the preview travel from the conversation to its place in the analysis, as Add to analysis does, and it stays there as a preview. The frame of a preview and the rule of what is new share three colours that move very slowly. When a preview is added, its border closes, folds to the left and becomes the rule of what is new, without the figure leaving the page.

## Scope

In:
- The dashed frame at full size, of a preview and of an option of the Assistant: three colours that turn slowly, icon and words included, and more air round the figure
- The rule of "New in version N": the same colours, moving slowly, on everything a version added or changed
- The travel of Add to analysis with a thin border of the same colours, towards a space with the same dashes
- The travel of the eye, which ends as a preview
- The border that folds into the rule on adding, with or without the eye before
- The tag "New in version N" as a soft tint of the same colours
- Adding the chosen options (#778): a sign of work from the click to the new version, the page going to the place, and each chosen option travelling to it
- What happens when the travel is cancelled, replaced, fails, is slow or cannot be seen

Out:
- The travel of the eye of an option (pending row 375)
- The count "1 new in this version" and the buttons: they stay blue
- What a reload finds while the chosen options are being added (step 11 of #778; pending row 376: it needs the Assistant service)
- How long an add takes (#671)
- Trails of light behind the copy: tried and dropped by the owner
- Motion on leaving: the eye again and Discard take the frame away at once
- When the Assistant offers a preview, and its words

## Decisions from the briefing

Decided by the owner on the proposal canvas, folded into canvas version 97 and Analysis brief v20.

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | How the eye brings the part | The travel of Add to analysis; it stays inside the preview frame | It says where the thing went and that it is the same thing |
| 2 | Which colours | The series colours 2, 5 and 4 (violet, pink, orange), never the light blue | The light blue was too much; three colours in all steps keep the travel and the frame as one |
| 3 | Does the frame keep the colours at rest | Yes, turning once every 14 s; the dashes stay still; the icon and words take them too | A little life, not decoration in a hurry |
| 4 | What happens on adding | The border closes, folds left and is the rule of what is new | The preview and the new part are the same thing |
| 5 | The rule of what is new | The same colours, moving slowly, for every new or changed part | One language |
| 6 | The figure and the border were too close | About 30 px of air on each side; the frame is wider than the text | Asked for by the owner |

Settled by logic, told to the owner and agreed:

| # | Case | What happens |
|---|---|---|
| 7 | The eye again, or Discard, during the travel | Cancelled at once; the page is as it was |
| 8 | The eye of another preview | The first goes at once, the new one travels |
| 9 | The add fails | The preview is there as before, with today's message |
| 10 | The add is slow | The border does not fold until the new version is ready |
| 11 | The analysis is closed, or shows an earlier version or Source | The newest version opens and the part appears in its frame with no travel |
| 12 | Reduced motion | Colours still, nothing travels nor folds, everything is in its place at once |
| 13 | Dark theme | The same colours, with lighter words |
| 14 | Add pressed in the frame or in the box of the conversation, the eye being on | The same: nothing travels, the border folds |

Issue 778, decided by the owner on its proposal canvas (canvas version 99, Analysis brief v21) and on 2026-12-22:

| # | Question | Answer | Why |
|---|---|---|---|
| 15 | How chosen options enter the analysis | They travel from the box to a frame that keeps turning, "Being added to the analysis", until the version is made, and it folds into the rule | The language of a preview; parts never appear from nothing |
| 16 | The add fails after they travelled | The frame closes, the page is as it was, the turn says it failed with Retry; the box does not come back | The web alone can do it |
| 17 | The tag "New in version N" | A soft tint of the three colours, moving slowly, strong text | It follows the rule |

Settled by logic: the work line reads "Adding the N chosen to the analysis", also for "Add all N"; the page goes to the place at the click and never moves a person who scrolled afterwards; options with nothing to draw do not travel; with an earlier version or Source open, the newest opens in Visual and nothing travels; parts that follow one another count as one new part, so step 4 of the issue reads "1 new in this version" when the two are together.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | The frame, its words, the rule of what is new | `.agents/skills/ui/SKILL.md`, `packages/ui/src/components/preview-box/proposed-part.tsx`, `packages/ui/src/page/new-mark.tsx`, `packages/ui/src/styles/styles.css` (about lines 799 to 882) |
| `apps/web` | The travel, the space in the page, the fold | `apps/web/README.md` (about lines 149 to 153, rewritten with the code), `apps/web/src/stores/part-pull.ts`, `apps/web/src/pages/conversation/PartPull.tsx`, `apps/web/src/artifact-frame/frame/` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-colours-of-what-is-new` | The frame and the rule carry the three colours | 2 |
| `02-the-movement` | The part travels with both buttons and the border folds into the rule | 3 |
| `03-adding-the-chosen` | Adding the chosen options shows its work and takes the page to them | 3 |

## Design gaps recorded

Rows 375 (whether the eye of an option travels) and 376 (a reload while the chosen options are being added) of `docs/design/05-pending.md`. Row 367 is closed.

## Open questions

None.
