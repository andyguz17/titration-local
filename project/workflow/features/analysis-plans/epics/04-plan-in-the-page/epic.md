# Epic 04 · Plan in the page

Feature: `analysis-plans` · Status: see `state.json`

## Goal

The person sees and drives the Plan from the dock and the page: the Plan card shows the name and the steps with Reject and Approve plan, then the progress of each step with a link to its block, "Superseded" when a new plan replaced it, and "Stopped after step N of M" with the reason and a Continue button; a question from the Assistant appears in the card with its option buttons while the block it is about says "Question in the Conversation" in the Editor; the page selects the block of the current step; the analysis title in the head is edited in place; Describe it is absent when the Assistant is off or unavailable; no copy says "chat", "delegated task" or "Pause".

## Why this is one testable unit

Everything is visible in the browser on the Editor and in the dock, driven with fixed requests to the Assistant; the stored state is checked with `GET /conversations/:id` and `GET /analyses/:id`.

## Start

Same servers as epic 03 (titration with samples and `Documents__Path`, mcp, assistant with `ASSISTANT_MCP_URL` and `ASSISTANT_TITRATION_URL`, web on 5184 with `VITE_ASSISTANT_ENABLED=true`), run in `/home/andres/Helios/titration/.claude/worktrees/analysis-plans`; `ANTHROPIC_API_KEY` inherited by the Assistant's terminal.

Open: http://localhost:5184/analyses/pending-by-weekday/editor. Ready when: the Editor shows its blocks, `curl -s http://localhost:3010/health` has `"mcp":"available"`.

Requests below are typed in a Conversation opened with Ask in the head, then Enter; wait until Send is back (up to 180 s) unless a step says otherwise.

## Scenarios

### S1 · The Plan card, approved and followed

- Given: the Editor
- When: the person asks "Propose a plan with confirm_plan named Demo with three steps of kind other (say A, say B, say C); after I approve, do them with plan_step"
- Then: a Plan card with "Name: Demo", three steps, Reject and Approve plan, the composer "Waiting for your answer"; after Approve plan the card shows "Plan approved HH:MM", each step turning to done with its line, and ends "3 of 3 done"

### S2 · Superseded

- Given: a Plan card waiting
- When: the person types "change step 2 to say Z"
- Then: the old card reads "Superseded" without buttons and a new card with the revised steps appears

### S3 · A question on a block

- Given: a Plan whose step 2 asks "Keep observation discharges?" with options Keep them in and Leave them out about block 2
- When: the Assistant reaches step 2
- Then: the card shows the question with the two buttons, the composer "Waiting for your answer", the row of block 2 in the Editor reads "Question in the Conversation" and the detail band "The Assistant is asking about this block. Answer in the Conversation."; pressing Keep them in clears both and the Plan goes on

### S4 · Stopped and Continue

- Given: the Plan of S3 just approved, the Assistant working on step 1 (the composer shows the square Stop instead of Send; while a question waits there is no Stop, decision 6)
- When: the person presses the composer's Stop before the question appears
- Then: the card reads "Stopped after step N of 3 · stopped" with the done steps' lines kept and a Continue button; Continue makes the question appear and, answered, the Plan finishes "3 of 3 done" (pressing Stop again after answering stops it again, as any turn)

### S5 · The title

- Given: the Editor head
- When: the person clicks the title, types "Pending by weekday v2" and presses Enter
- Then: the head shows the new name; `GET /analyses/pending-by-weekday` has it; Esc while editing keeps the old name

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-plan-card` | M | 02-plan-in-the-service/04 | The `Plan` component wired: name, steps, Approve plan, progress, Superseded, Stopped and Continue; the page follows the step |
| `02-inline-question` | M | 02-plan-in-the-service/03, 01 | The question in the card with option buttons; "Question in the Conversation" on the block |
| `03-editable-title` | S | 02-plan-in-the-service/01 | The title in the head edited in place |
| `04-states-and-vocabulary` | S | 03-describe-it/01, 01 | Absent and unavailable states, the vocabulary pass, READMEs |
