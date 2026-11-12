# Conversation order: the Question where it happened

Slug: `conversation-order-and-scroll` · Created: 2026-11-05 · Branch: `feat/conversation-order-and-scroll` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/conversation-order-and-scroll`

## Request

`github issues: 113, 37`

Issue #113 (Andy, 2026-11-05): "Assistant: a Plan proposed after an answered Question is drawn above it, inverting the order of the Conversation." The Assistant investigates, finds it cannot do what was asked and puts a Question to the person with `ask_person` (a Question card with choices, outside any Plan). The person answers. The Assistant then proposes a Plan and the Plan card appears above the Question card, which stays on screen with its "Answered: …" line under it. After Approve plan the Question keeps its full card under the running work, between the trace of the run and the status line. Wanted: decide on a proposal canvas and build either "an answered Question folds into the Conversation" or "cards in the order they happened"; the card that waits for the person is always the last card of the turn; the trace keeps its texts; questions inside a Plan step keep their place; the Analysis canvas and the module brief's Decision log are updated.

Issue #37 (manual validation of analysis-assistant): "Conversation does not scroll to the newest message and the page scrolls behind the dock." **Not built here.** The same day, the feature `frame-scroll` (issues #114, #105, #37; `.claude/workflow/features/frame-scroll/`) took #37 with its decision 3: the Conversation follows the newest text while the person is at the bottom, scrolling up pauses, returning to the bottom resumes, sending goes to the end, no new control. This feature leaves #37 to it; see decision 2 below.

## Understanding

A Conversation reads top to bottom in the order things happened. A Question the Assistant asks outside a Plan is a card with choices only while it waits, and it is then the last thing in the turn; once answered it reads as a plain exchange in the thread, in the place where it happened, and the Plan card that follows is the newest card. Nothing settled is ever drawn under the card that waits or under the running Plan. The decided states land on the official canvases first, as the `plan-feedback` feature did.

## Scope

In:
- A stand-alone Question (no `planStep`) is drawn where it happened in the turn: before the Plan card when it was asked before the Plan was proposed. While it waits it is the last card of the turn, the trace line reads "Waiting for your answer" and nothing spins.
- Once answered, the Question loses its frame and its choices: the question as Assistant text, the answer as the person's line, no "Answered:" prefix. A turn that closed before the answer reads "Stopped · not answered" in its status line.
- The Plan card, its trace line and nothing else close a turn whose Plan runs; the status line of the turn never sits under the Plan with a settled Question between them.
- Analysis canvas v26 (three artboards: the Question waiting, answered with the Plan waiting, answered with the Plan running), Shell canvas v16 (one artboard: the Question answered in a simple turn and one never answered), briefs with Decision log rows, `03-artifacts.md`, `apps/web/README.md` "Assistant dock" section. The proposal canvas is deleted at the end.

Out:
- Issue #37 (scrolling, the Conversation following the newest line, the page never scrolling as a whole): feature `frame-scroll`, analyzed 2026-11-05 in another session. The "New in the conversation" line drawn on the proposal canvas (S2) is not built; it stays on the proposal canvas as a dropped alternative until that canvas is deleted.
- Questions inside a Plan step (`planStep` set): already decided (A26) and unchanged.
- The look of the Question card while it waits: it keeps today's frame (Proposal frame, head "Question", the question with its choices); only its place and its answered state change.
- The assistant service and its contract: no new event, field, sequence number or timestamp; the order comes from the turn's steps as they already arrive.
- Dock width, the All conversations list, the composer: unchanged.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | What happens to a stand-alone Question once answered: fold into the thread, or stay a card placed in order? | Fold (issue option 1). Drawn and confirmed on the proposal canvas "Analysis · proposal 2026-11-05" (artboards Q1–Q4): while it waits, the card is the last thing in the turn; answered, the question reads as Assistant text and the answer as the person's line, in the place where it happened; the Plan card follows as the newest card; a turn closed without the answer reads "Stopped · not answered". | Andy: "Vamos con la 1 … Perfecto me convence". Alternatives listed and dropped: a card that dims in place (keeps frames above the one that waits, stacks with several questions), the exchange hidden inside the trace (hides what the person decided), the answer as a new turn (splits one task in two turns and breaks the resume contract). |
| 2 | How does the Conversation follow the newest message (#37)? | Owned by `frame-scroll` (same day, decision 3 there: follows while at the bottom, pauses when scrolled up, resumes at the bottom, sending goes to the end, no new control). Andy confirmed here that the Conversation must follow new content "para dar la experiencia real de chat" and has its own scroll that never moves the Shell; both briefings agree on that. The "New in the conversation" line this briefing drew (S2) is a variant `frame-scroll` chose not to build; if Andy wants it, it is a small follow-up on that feature, not part of this one. | Two sessions analysed #37 the same day; one owner avoids two implementations of the same behaviour (AGENTS.md rule 18). |
| 3 | One trace line or two around the answered Question? | One trace line per turn, above, covering all work before the Plan, "Asking you a question" included; the exchange sits under it. | Shell v15 decided one trace line for every turn; splitting it was dropped for coherence. Drawn on Q2 and Q3. |
| 4 | How does the person's answer look in the thread? | Like every line of the person: the accent left border and semibold text, no "Answered:" label. | The context (question above, Plan below) says what it is. Drawn on Q2–Q4. |
| 5 | Where do the decisions land? | On the official canvases first (Analysis v26, Shell v16), briefs' Decision logs, `03-artifacts.md`; no pending row. | AGENTS.md rules 4 and 10, as `plan-feedback` did on 2026-11-03. |

Givens stated during the briefing (from the repo or following from the decisions): the trace label while a stand-alone Question waits is "Waiting for your answer" and the composer placeholder reads the same; a typed answer folds the same way as a pressed choice.

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `docs/design/mockups/analysis/build_analysis.py` and its `.dc.html`, `canvas.json` | Three artboards for the stand-alone Question; canvas republished as v26 | `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/mockups/artboard-contract.md`, `.claude/workflow/features/conversation-order-and-scroll/proposal.py` |
| `docs/design/mockups/shell/build_shell.py` and its `.dc.html`, `canvas.json` | One artboard: the Question in a simple turn, and one never answered | same |
| `docs/design/modules/02-analysis/brief.md`, `docs/design/modules/00-shell/brief.md`, `docs/design/03-artifacts.md` | Walkthrough, artboards tables, States, Decision log rows, registry versions. `frame-scroll` adds its own Decision log rows to the same briefs; merge, do not overwrite | `.agents/skills/design-brief/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md` |
| `apps/web/src/shell/AssistantConversation.tsx`, `AssistantQuestionView.tsx`, `AssistantTrace.tsx`, `trace.ts`, `AssistantTurnStatus.tsx` | The turn drawn in the order it happened; the answered Question folded; the waiting label; "Stopped · not answered" | `apps/web/README.md`, `.agents/skills/ui/SKILL.md`, `docs/design/modules/02-analysis/brief.md` point 9, `docs/design/modules/00-shell/brief.md` S4l and States |
| `apps/web/src/stores/assistant.question.ts`, `assistant.types.ts` | Where a stand-alone question lives on the turn (a step of `turn.steps`, `name === "ask_person"`, no `planStep`) | `docs/decisions/0018-assistant-contract.md` amendment of 2026-10-25 |
| `apps/web/README.md` | "Assistant dock" section describes the order within a turn; must tell the truth (rule 13) | — |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-design-folded` | The official canvases show the decided states (Analysis v26, Shell v16), the briefs carry the Decision log rows, the registry names the versions; the proposal canvas can be deleted | 3 |
| `02-question-in-order` | In the dock a stand-alone Question waits as the last card of its turn and, answered, reads as an exchange in the thread where it happened; the Plan follows it | 2 |

## Design gaps recorded

None. Every state was decided on the proposal canvas https://claude.ai/artifact/1dUkre7WJN9G5RCYyJqn5E (artboards Q1–Q4; S1–S3 are the dropped scroll variants, see decision 2; its generator is `proposal.py` in this folder) and lands on the official canvases in epic 01. The proposal canvas is deleted once epic 01 is merged.

## Open questions

None. The briefing does not end with open questions.
