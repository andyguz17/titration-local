# What a turn changed, a preview in the answer, and Add to analysis

Slug: `analysis-preview-in-conversation` · Created: 2026-12-16 · Branch: `feat/analysis-preview-in-conversation` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/analysis-preview-in-conversation`

One pull request delivers three features of the roadmap: `conversation-turn-summary`, `analysis-preview-in-conversation` and `analysis-add-from-preview`. Their briefs, in the repo: `docs/modules/01-conversation/conversation-turn-summary/brief.md` (TURN), `docs/modules/02-analysis/analysis-preview-in-conversation/brief.md` (PREVIEW), `docs/modules/02-analysis/analysis-add-from-preview/brief.md` (ADD).

## Request

"/analyze analysis-preview-in-conversation", then, in the briefing: "to avoid this it would be good to work on analysis add from preview here too, in the same PR, so we do not leave Add empty", and "then we do the 3 inside this PR, it makes no sense to have them apart, they are atomic".

## Understanding

An answer of the Assistant that holds something for the analysis carries a small preview of it, drawn with the real data. The person discards it, leaves it for later or adds it. Added, it travels to the end of the page and the analysis is the next version; Take it out makes the version after that, without the part. What the person did with a button stays in the conversation as a small tag on their side, and what changed stays as one list with a check per line. All of it is there when the conversation is opened again.

## Scope

In:
- Everything under "In" of the three briefs, as the decisions below settle it

Out:
- What the eye opens (`analysis-preview-full-size`): the eye is drawn disabled
- Options drawn in the analysis (`assistant-options`, built): they stay as they are
- The box of the Assistant's questions (`assistant-question-box`), "Opened ..., your saved analysis" (`assistant-opens-saved`), what Publish asks (`playbook-publish-asks`)
- Migration or backfill of stored conversations: everything stored is wiped on deploy
- A release

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What does the quiet line say after Discard? | `Preview discarded` | Short, neutral, does not read as a failure and offers nothing back |
| 2 | A control whose work another feature builds | Drawn disabled, with its tooltip, until its feature ships. With decision 3 this is only the eye | A button that looks alive and does nothing misleads. Overrides "the eye is pressable" in PREVIEW |
| 3 | One pull request or several? | One, with the three features | The owner sees them as one atomic thing; Add never reaches `main` empty |
| 4 | What is seen after Take it out? | The tag `You chose Take it out` on the person's side, then a list `Took out the table **<name>** · Version 3`. The link on the earlier row goes; the row stays | The whole history stays; nothing said about version 2 is rewritten |
| 5 | Which buttons leave the tag? | Every button that changes something: Save to Library, Save as playbook, Publish (each of its forms), Create report, Take it out. Add to analysis says `You added the table to the analysis` | One reading everywhere: what you did, what changed. It stays as history. Chosen on a picture of both options |

## Settled by logic

1. A preview appears when its part is drawn and checked, not while the answer is being written. One whose data cannot be read is not shown; the Assistant is told why and can fix it.
2. Previews exist only with an analysis open beside the conversation. With none, the first answer with data makes the analysis, as today.
3. With an earlier version open, Add and Take it out work on top of the latest version and show it.
4. While Add works its button shows it is busy and cannot be pressed twice; the motion starts when the part is ready.
5. Add, Discard or Take it out that fails is always told, and everything stays as it was, ready to try again.
6. When the preview or the analysis is not in view, or motion is reduced, nothing travels: the part is in its place at once.
7. Kinds: "You added the chart to the analysis", "You added the number to the analysis"; rows start "Table", "Chart" or "Number".
8. Take it out is not offered for a part the latest version no longer has.
9. Choosing an option and answering a question look as today, with no extra tag.
10. The Assistant's turn ends with at most one list. A button pressed after a turn writes its own tag followed by its own list, placed after the last turn there was when it was pressed (the picture the owner chose shows it so). "A turn never has two lists" in TURN is read this way.
11. A line of a version reads "<the sentence of the change> · Version N"; version 1 reads "Analysis made · Version 1". A version that added parts has one row per part, then "Version N".
12. A press is told to the Assistant in the context of the next turn (added, discarded, taken out), so it knows what the page holds.
13. The line under the composer follows the waiting previews of the latest answer: one, "An answer shows what can go in the analysis. It goes in when you add it."; two or more, "Each preview is added or discarded on its own."; none, the sentence of today. The sentences for waiting options and for an earlier version open go first.
14. A part's id that the page already uses gets a new one when it is added.
15. "Keep" exists in no page of the product today, so there is no section with Keep and Discard to remove.
16. On a narrow window the head of a preview cuts the name with an ellipsis and keeps the words at the right.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `packages/ui` | The tag, the list, the preview box | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` |
| `apps/web` | The conversation, the composer line, the frame that draws a part, the motion | `.agents/skills/ui/SKILL.md`, `apps/web/README.md` |
| `services/assistant` | Previews kept with the turn, presses kept with the conversation, the tool, the knowledge files | `.agents/skills/backend/SKILL.md`, `services/assistant/README.md` |
| `services/titration` | Add a part, take a part out, the calculations a preview brings | `.agents/skills/backend/SKILL.md`, `services/titration/README.md` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-what-you-did-and-what-changed` | The tag, the list, and no grey line left between paragraphs | 5 |
| `02-preview-in-the-answer` | A preview with real data, left or discarded | 3 |
| `03-add-and-take-out` | Add makes the next version, Take it out the one after | 4 |
| `04-motion` | The preview travels to its place | 1 |

## Design gaps recorded

Rows 354 to 356 of `docs/design/05-pending.md`.

## Open questions

None.
