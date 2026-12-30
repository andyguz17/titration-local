# The same choice for what is not a chart

Slug: `assistant-options-non-chart` · Created: 2026-12-15 · Re-scoped: 2026-12-15 · Branch: `feat/assistant-options-non-chart` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/assistant-options-non-chart` · Pull request: https://github.com/HeliosSoftware/titration/pull/599

## Request

`docs/modules/02-analysis/assistant-options-non-chart/brief.md` (feature brief, module 02-analysis), invoked as `/analyze assistant-options-non-chart`.

Second `/analyze` on the same slug, after the manual validation of 2026-12-15 failed. The owner, verbatim (Spanish): "el agente no debería traer cosas que ya existen en la página […] no necesitamos que nos muestre in the page today, la idea de este feature es mostrar opciones de cosas nuevas que van a entrar, no necesitamos feedback de lo que hoy ya existe, es añadir complejidad innecesaria" and "Si quiero quitar algo del analysis debería bastar con decirle al agente retira esto".

## Understanding

Today an open request about a chart gets options drawn inside the analysis, to tick and add. After this feature the same block serves a choice that has nothing to draw: each option is a tick box, a name and one line. Options are only new things that would enter the page; nothing the page already has is offered, nothing arrives ticked, and the buttons are the ones the block already has. Taking something off the page is a precise request the person writes in words, done as one next version.

The branch already holds a first build (commits 5e07f463 to 71cb5cef) that also offered what the page has, ticked on arrival ("On the page today"). This re-scope takes that whole idea out of the product, the guidance, the decision record and the boards, and keeps the option with nothing to draw.

## Scope

In:
- An option with nothing to draw: tick box, name and one line, the box as tall as its text (built; kept)
- A choice where no option has a drawing shows no "Drawn with your data. Hover a chart to read its values." and its field reads "None of these? Say what you want instead" (built; kept)
- Removal of the option that stands for something on the page: the field `onPage`, the ticks on arrival, the prefixes "On the page today · " and "New · ", the label "the page is unchanged until you choose", the foot line that counts and names what leaves, the button "Use the N chosen", the result with `stays`, `added` and `leaves`
- The Assistant's guidance: options are only what the page does not have; taking something off the page is done when asked in words
- Board A22 redrawn with new options only, the board with Hospital unticked removed, the board after choosing adjusted; briefs and pending rows in line

Out:
- Whether the Assistant draws an option or not for a given request: its judgement (observed 2026-12-15: a new filter arrived drawn)
- Where a control added by a choice lands on the page and which figures follow it: the Assistant's judgement; pending row raised by this re-scope
- The Assistant giving the text of the field (pending row 331)
- A mark for a control that is new (pending row 330, `analysis-new-mark`)
- A way to get the missing data from an option that is not possible (rows 328 and 332, `tasks-from-conversation`)
- Permission-limited states (pending row 234)

## Decisions from the briefing

Rows 1 and 2 are the owner's (2026-12-15, after the manual validation). Rows 3 to 8 were settled by logic by the analyst and told to the owner, who approved the structure.

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Does a choice show what the page already has? | No. Options are only new things. Nothing arrives ticked. | Owner: feedback on what exists is unneeded complexity. |
| 2 | How is something taken off the page? | The person says it in words ("take out the gender picker"); the Assistant does it as asked, one version. | A removal is a precise request; a precise request never gets options. |
| 3 | What happens to what was built for "On the page today"? | It is removed everywhere: tool input, stored offer, result of the choice, web contract, block, stories, tests, guidance, ADR amendment. No dead code, no unused field. | AGENTS rules on dead code; nothing stored needs keeping (everything stored is wiped on deploy). |
| 4 | Label and buttons of a choice with nothing drawn | The ones the block has for charts: label "The Assistant is waiting for your choice · not in the analysis yet", "Cancel", "Add all", "Add the N chosen", "More options". | One block, whatever is chosen. |
| 5 | Field and foot of a choice where nothing is drawn | No "Drawn with your data. Hover a chart to read its values."; the field reads "None of these? Say what you want instead". With at least one drawing, today's texts. | Already built and validated; the existing texts would be false. |
| 6 | The line under a name | The Assistant's alone; the product writes no prefix. | The prefixes existed only to tell on-the-page from new. |
| 7 | Boards | A22 (`Options-Filters`) shows the two new options and the one not possible, one new ticked, "Cancel", "Add all" and "Add the 1 chosen"; `Options-Filters-Unticked` is deleted; `Options-Filters-Chosen` names only what was chosen. | The boards follow decision 1. |
| 8 | Does the Assistant know what the page has? | Yes, it reads the page before offering, so that it never offers as new what is there. That is context for it, not something shown. | Owner: "parece faltarle contexto de lo que tenemos". |

## The contract of a choice, as this feature leaves it

Everything of ADR 0045 and of `assistant-more-options` stays, with the first amendment of 2026-12-15 (a possible option is drawn or not drawn). The second amendment of 2026-12-15 (an option may stand for what the page has today) is withdrawn.

- An option that is possible has one of two forms: drawn (it has `source`) or not drawn (`drawn: false` in the tool's input, no `source`, no calculations). What is stored and sent to the web simply has no `source`.
- No option carries `onPage`: the tool's input, the stored offer, the frames sent to the web and the web's types do not have the field.
- `waitingFor.chosen` of a new wait is empty, as before this feature.
- The result of a choice is the one it was before the second amendment: each chosen option with id and name, and `source` only when drawn. No `stays`, `added`, `leaves`.
- Offering makes no version; what follows the choice is one change and one version.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design/mockups/conversation-first`, `docs/design/modules/02-analysis`, `docs/modules/02-analysis/assistant-options-non-chart`, `docs/design/05-pending.md`, `docs/design/03-artifacts.md` | A22 redrawn, one board deleted, one adjusted, briefs and pending rows | `.agents/skills/mockup-artboards/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md`, `.agents/skills/design-brief/SKILL.md` |
| `packages/ui` (`src/components/options/options-offer.tsx`, its stories and test) | the block without the on-the-page form | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` |
| `apps/web` (`src/services/assistant/assistant.contract.ts`, `src/artifact-frame/messages.ts`, `src/artifact-frame/frame/offer-block.tsx`, `src/stores/assistant.offer.ts` and their tests) | the option without `onPage`, no ticks on arrival | `.agents/skills/ui/SKILL.md`, `apps/web/README.md` |
| `services/assistant` (`src/conversation/tools/offer-options.ts`, `send-turn/turn-recorder.ts`, `resume-turn/`, their specs, `infrastructure/agent-knowledge-files.spec.ts`, `.agent/skills/product/analysis-page/SKILL.md`) | the offer and the result without `onPage`; the guidance | `.agents/skills/backend/SKILL.md`, `services/assistant/README.md`, `services/assistant/src/conversation/tools/README.md`, `docs/decisions/0045-assistant-offers-options-inside-the-analysis.md` |

The commits that brought the idea in, for the implementer to read as the map of what leaves (`git show <commit>` in the worktree): dc706102, 1fe78e9b, 6ff99b22, c28ef34a, 71cb5cef (code and guidance) and 6021693b (boards and briefs).

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design-only-new` | The canvas, the briefs and the pending rows show a choice of new things only | 1 |
| `02-only-new-things` | An open request that is not about a chart gets options with a name and a line, none ticked, none for what the page has; adding makes the next version | 4 |

The epics of the first analysis (`01-design-fold`, `02-option-without-drawing`, `03-already-on-the-page`) are superseded; their folders are kept under `superseded/` for the record and are not in `state.json`.

## Design gaps recorded

Rows 330 to 332 of `docs/design/05-pending.md` stay; row 331 loses its mention of a choice with something on the page. One new row: a control added to the page by a choice may land anywhere on the page and move only part of its figures (observed 2026-12-15); open, the Assistant's judgement today. Both edits are made by ticket `01-design-only-new/01-boards-only-new`, on the branch.

After that ticket the canvas "Titration · conversation first" (https://claude.ai/artifact/DgqrKKYf5xFRdbMAXcgBBm, version 76 today) is published again by the orchestrator.

## Open questions

None. The briefing does not end with open questions.
