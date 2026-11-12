# Epic 02 · The Question in the order it happened

Feature: `conversation-order-and-scroll` · Status: see `state.json`

## Goal

In the Assistant dock a Question asked outside a Plan is drawn where it happened. While it waits it is the last card of its turn, the trace line reads "Waiting for your answer" and nothing spins. Once answered it is no longer a card: the question reads as Assistant text and the answer as the person's line, in the place where it happened, and the Plan card the Assistant proposes next follows it as the newest card. After Approve plan the card and its trace line close the turn; nothing settled is drawn under them. A turn that closed before the answer reads "Stopped · not answered".

## Why this is one testable unit

A person asks the Assistant to put a question before proposing a Plan, answers it and watches the dock: the order of what they see, from top to bottom, is the whole check.

## Start

From the worktree `/home/andres/Helios/titration/.claude/worktrees/conversation-order-and-scroll`, with `ANTHROPIC_API_KEY` in the environment (never printed):

```sh
python3 /home/andres/Helios/titration/.claude/workflow/features/conversation-order-and-scroll/start_stack.py
```

(The script runs `aspire run -- --Assistant:Enabled=true` in the worktree's `apphost/` with the key as a parameter and never prints it.) If a stack is already up on the default ports, reuse it.

Open: http://localhost:5174/analyses, the first analysis, `Ask`. Ready when: `GET http://localhost:5174` answers 200 and `curl -s http://localhost:3000/health` contains `"mcp":"available"`.

## Scenarios

### S1 · The Question waits as the last card

- Given: the Editor of an analysis with a new Conversation
- When: the person types `Before you propose anything, ask me with ask_person "Keep observation discharges?" with options "Keep them in" and "Leave them out". After my answer, propose a plan with confirm_plan with one step of kind other that says my answer. After I approve, do it with plan_step.` and sends it; waits until two buttons appear (up to 60 s)
- Then: top to bottom in the turn: the person's question, the trace line reading "Waiting for your answer" (no spinner anywhere in the dock), and a framed card headed "Question" with the question and the buttons `Keep them in` and `Leave them out`. Nothing under the card. The composer placeholder reads "Waiting for your answer".

### S2 · Answered, the Question folds and the Plan follows

- Given: S1
- When: the person clicks `Keep them in` and waits until `Approve plan` appears (up to 60 s)
- Then: top to bottom: the person's question, the trace line (spinner gone, reading "Worked for N s · k steps"), the text "Keep observation discharges?" as plain Assistant text with no frame and no buttons, the line "Keep them in" drawn like the person's lines, then the Plan card with `Reject` and `Approve plan`. No "Answered:" text anywhere. The Plan card is the last card of the turn.

### S3 · Approved, nothing settled under the Plan

- Given: S2
- When: the person clicks `Approve plan` and waits until the footer reads `1 of 1 done` (up to 60 s)
- Then: the exchange (question text, "Keep them in") stays above the Plan card; under the card only the trace line (and the closing answer when the Plan says one); the text "Keep observation discharges?" appears once in the dock, above the card, never under it.

### S4 · Stopped before the answer

- Given: the worktree. The live stack cannot reach this state from the dock: the composer offers no Stop while a stand-alone Question waits and a reload keeps the turn waiting (manual validation 2026-11-05); only the Assistant service closes such a turn, so the state is checked on the component and on the canvas.
- When: the person runs, from the worktree, `env PATH="/home/andres/.nvm/versions/node/v26.13.0/bin:/usr/local/bin:/usr/bin:/bin" pnpm --filter @titration/web exec vitest run src/shell/AssistantQuestionView.test.tsx --reporter=verbose -t "unanswered"`, then opens the Shell canvas artboard `Assistant-Question`
- Then: the test whose name contains `unanswered` passes (the question as plain text, no choices, status `Stopped · not answered`), and the second turn of the artboard shows the same words under the question text, with no framed card.

### S5 · Questions inside a Plan step are unchanged

- Given: a new Conversation
- When: the person sends `Propose a plan with confirm_plan with two steps of kind other: step 1 say A; step 2 ask me with ask_person "Keep observation discharges?" with options "Keep them in" and "Leave them out", then say the answer. After I approve do both with plan_step.`, approves and waits for the two buttons
- Then: the question with its buttons is inside the Plan card under step 2 (as before); the footer ends `waiting for your answer`.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-question-before-plan` | M | none | A stand-alone Question is placed by its position among the turn's steps relative to the Plan; while it waits it is the last element of the turn and the trace reads "Waiting for your answer" |
| `02-answered-question-folds` | S | `02-question-in-order/01-question-before-plan` | The answered Question has no frame, no choices, no label; "Stopped · not answered"; README "Assistant dock" section tells the new order |
