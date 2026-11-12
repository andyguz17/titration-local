# Plan feedback

Slug: `plan-feedback` · Created: 2026-11-03 · Branch: `feat/plan-feedback` · Worktree: `/home/andres/Helios/titration/.claude/worktrees/plan-feedback`

## Request

`plan-feedback: issues #39 #50 #59 #60, proposal canvas https://claude.ai/artifact/2hoG4Xvj29T7y2bZWXW6F9 confirmed 2026-11-03`

Andy, describing the problem on 2026-11-03: while the Assistant thinks, the dock shows a spinner next to the current thought or operation, and that is right. Approving a Plan breaks it: a second copy of the Plan card is drawn under the first, the spinner moves out of the card and the Conversation fills with the whole trace (every thought and tool call), and at times the spinner disappears while the Assistant keeps building, so the page looks blocked and lies. Wanted: one Plan card from proposal to the end; after Approve plan the spinner sits in the step in progress where its check will land, a collapsible line under the card shows the last line of the trace and opens to the whole trace, and the check moves step by step until the Plan is done. Confirmed on the proposal canvas (eight frames, 2026-11-03) and extended to every turn: "tanto para plan como para respuestas simples, usamos un mismo formato". The feature leaves nothing pending: the design lands on the official canvases and the rules say how a delivery decision is recorded.

## Understanding

A person asks the Assistant something or approves a Plan and always sees the same thing: one quiet line under the question (or under the Plan card) with a spinner and the last thing the Assistant thought or did, which opens to the full trace when they want it, and folds into "Thought for N s" or "Worked for N · k steps" when the turn ends. A Plan lives in the card the person approved: its steps show a spinner on the one in progress, a check and a result line on the ones done, the question inline with no spinner anywhere when the Assistant waits for an answer, and "Stopped after step N of M" with Continue when it stops; Continue and the hand-over from New analysis to the Editor keep feeding that same card, so nothing is drawn twice and something moves from the moment Approve plan is pressed. The design is on the Analysis and Shell canvases as their current versions, and the rules of the repo say that a state decided during delivery is drawn and recorded the same way before it is built.

## Scope

In:
- One collapsible trace line for every turn (Plan or not): while the turn runs, a spinner and the newest line of the trace (the last thinking sentence or the last tool line, whichever arrived last); opened, the whole trace with its lines, durations and Open links; closed again by the person; closed after a reload.
- The finished label: "Thought for N s" when the turn used no tools, "Worked for N · k steps" when it did (k = tool lines); the trace of a Plan turn is grouped under "Step n · <title>" headers from the recorded `plan_step` calls.
- The Plan card: the step in progress shows the dock's spinner in the glyph column; pending steps the small circle; done steps the check and their result line; the asking step the triangle, the inline question and no spinner anywhere while the Plan waits.
- One card per Plan: a continued turn (Continue, or the hand-over of Describe it) renders no card of its own; its progress, stop line and Continue land on the card of the turn that proposed the Plan.
- Right after Approve plan: step 1 spins and the trace line reads "Starting step 1…" before the service answers; the hand-over to the new analysis shows no "Stopped".
- Rules and design: AGENTS.md rules 4 and 10, the `ui` and `refine-canvas` skills say how a state decided during delivery lands (proposal canvas, original canvas as the current version, brief Decision log, `03-artifacts.md` entry with what changed); the Analysis canvas v25 and the Shell canvas v15 carry the decided artboards; pending rows 115, 123 and 124 close.

Out:
- Any change in `services/assistant`: the stored turn already carries the thinking, the steps in order (with the `plan_step` calls) and the Plan; the contract (ADR 0018) does not change. Amendment 2026-11-04: the stored `plan_step` step lacked `index`/`status`; ticket 02/03 adds them as the optional `stepUpdate` field of that stored step (recorder + types), the one exception.
- The failed step: it keeps today's rendering (red line under the step, "Stopped at step N of M · step failed", Continue); the spinner simply stops.
- Viewing the canvases without the Claude cloud: issue #92.
- Richer receipts of what the Assistant wrote ("Does now", pending row 91): the Open links inside the trace are the receipt for now.
- The `assistant-reliability` feature (the done gate, data profile, try endpoint): parallel session, its own branch.

## Decisions from the briefing

| # | Question | Answer | Why |
|---|---|---|---|
| 1 | Do turns without a Plan adopt the same collapsible trace, or only Plan turns change? | Every turn, one format: spinner + last line while working, opened on demand, folded when done. Action lines move inside the trace with their Open links. | One behaviour to learn; the noise of #59 exists in long ordinary turns too. Trade-off accepted: receipts of what was written are one click away. |
| 2 | Where does the design decision land: pending rows now and the canvas later, the canvas in the same PR, or a docs PR first? | Nothing pending. The rules change so a delivery decision is drawn on a proposal canvas, folded into the original canvas as the current version with a changelog entry, and recorded in the brief; this feature folds Analysis v25 and Shell v15 before the code tickets run. | Andy: "este feature no queda a medias, es un buen punto para arreglar nuestros workflows". Product decisions taken during delivery are valid and need a home. |
| 3 | Canvas versions: one page per version (rule 4 as written) or the current version only? | The canvas shows the current version only; history lives in git and in the `03-artifacts.md` row that says what changed against the previous version. Rule 4 and `refine-canvas` are amended to say so. | No canvas has version pages today (`pages: []` on both), so the rule was never practised; keeping two full sets per canvas doubles every publish; issue #92 moves history to the repo anyway. |
| 4 | Finished label of the trace line | "Thought for N s" when no tool ran (as today); "Worked for N · k steps" when tools ran, Plan or not. | Confirmed on the proposal canvas (frame P7); one wording rule for both kinds of turn. |
| 5 | What runs the acceptance of epics 02 and 03? | The Aspire stack with the Assistant enabled; a tool-using turn for epic 02; the three-step Demo Plan and Describe it for epic 03. | Same method as `analysis-plans`; the trace needs a real turn to fill. |

## Areas touched

| Area | Why | Read first |
|---|---|---|
| `AGENTS.md`, `.agents/skills/ui/SKILL.md`, `.agents/skills/refine-canvas/SKILL.md` | Rules 4 and 10 and the procedures for an undesigned state and for canvas versions | `AGENTS.md` rules 3, 4, 10; the two skills |
| `docs/design/mockups/analysis/build_analysis.py`, `docs/design/mockups/shell/build_shell.py` and their `.dc.html`, `canvas.json` | The Plan card and the trace line drawn as decided; canvases republished | `.agents/skills/mockup-artboards/SKILL.md`, `docs/design/mockups/artboard-contract.md` |
| `docs/design/modules/02-analysis/brief.md`, `docs/design/modules/00-shell/brief.md`, `docs/design/03-artifacts.md`, `docs/design/05-pending.md` | Decision logs, artboard tables, versions, rows 115, 123, 124 closed | `.agents/skills/design-brief/SKILL.md` |
| `packages/ui/src/components/assistant-panel/` (`working-line.tsx`, `thought.tsx`), `packages/ui/src/components/plan/plan.tsx`, `packages/ui/src/components/spinner/spinner.tsx` | The `Trace` component replaces `WorkingLine` and `Thought`; `PlanStep` running draws the spinner | `.agents/skills/ui/SKILL.md`, `packages/ui/README.md` (Assistant parts, fidelity) |
| `apps/web/src/shell/` (`AssistantConversation.tsx`, `AssistantWorking.tsx`, `workingLine.ts`, `AssistantActionLines.tsx`, `AssistantThought.tsx`, `AssistantConfirmation.tsx`, `AssistantPlanSteps.tsx`) and `apps/web/src/stores/` (`assistant.plan.ts`, `assistant.turns.ts`, `assistant.ts`, `assistant.types.ts`) | The trace composed for every turn; one card per Plan; immediate feedback after Approve | `apps/web/README.md` ("Describe it and the Plan", "Assistant dock"), `docs/decisions/0018-assistant-contract.md` (Plan amendment), `apps/web/src/services/assistant/assistant.contract.ts` |

## Epics

| Epic | Goal | Tickets |
|---|---|---|
| `01-rules-and-design` | The rules say how a delivery decision lands; the Analysis and Shell canvases show the Plan and the trace as decided; briefs and registry updated; nothing pending (done by the analyst in this session: publishing needs the Artifact tool) | 4 |
| `02-trace-line` | Every turn shows one collapsible trace line: spinner and last line while working, "Thought for N s" or "Worked for N · k steps" when done, the whole trace with Open links when opened, grouped by step for a Plan | 3 |
| `03-one-plan-card` | A Plan lives in one card from Approve plan to the end: spinner on the step in progress, immediate feedback after approval, the question with no spinner, Stopped and Continue on the same card, nothing drawn twice | 4 |

## Design gaps recorded

None. The decided states are drawn on the Analysis canvas v25 (`Create-Blank`, `Workbook-Task`, `Plan-Trace-Open`, `Plan-Asking`, `Plan-Done`, `Plan-Stopped`) and the Shell canvas v15 (`Assistant-Trace`), recorded in both briefs' Decision logs; rows 115, 123 and 124 of `docs/design/05-pending.md` close with this feature.

## Open questions

None. The briefing does not end with open questions.
