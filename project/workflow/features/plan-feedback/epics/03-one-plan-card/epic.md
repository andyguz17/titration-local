# Epic 03 · One Plan card

Feature: `plan-feedback` · Status: see `state.json`

## Goal

A Plan lives in one card from Approve plan to its end. Right after approval the step 1 glyph spins and the trace line under the card reads "Starting step 1…"; each step in progress shows the spinner where its check lands, done steps show the check and their result line, pending steps the small circle; when the Assistant asks, the step shows the triangle and the inline question, nothing spins anywhere and the footer says "waiting for your answer"; when the Plan stops, the same card ends with "Stopped after step N of M · <reason>" and Continue, and Continue (or the hand-over from New analysis to the Editor) feeds that same card: no second card, no "Stopped" during the hand-over.

## Why this is one testable unit

The whole life of a Plan is visible in the dock and the page, driven with fixed requests (the Demo Plan) and the real Describe it flow; the stored Conversation shows the continued turn carrying `continuedFrom` while the dock shows one card.

## Start

Same stack as epic 02 (`aspire run -- --Assistant:Enabled=true --Parameters:anthropic-api-key <key>` in the worktree's `apphost`). Open: http://localhost:5174/analyses, an analysis's Editor; for S5, http://localhost:5174/analyses/new.

Requests are typed in a Conversation opened with Ask in the head; "wait" means until the composer shows Send again (up to 180 s).

## Scenarios

### S1 · Approve and follow

- Given: the Editor
- When: the person asks "Propose a plan with confirm_plan named Demo with exactly three steps of kind other: say A, say B, say C. After I approve, do each step by saying the letter, calling plan_step running and done for each." and presses Approve plan
- Then: the card loses its buttons and dashed border at once, its footer reads "Plan approved HH:MM · 0 of 3 done", step 1 shows a spinner and the line under the card reads "Starting step 1…" before anything else arrives; then step 1 turns to a check with its line and step 2 spins, until "3 of 3 done" with three checks and no spinner; the line under the card reads "Worked for N s · k steps"

### S2 · The question

- Given: a Plan whose step 2 asks a question with two options (ask_person about a block)
- When: the Assistant reaches step 2
- Then: step 2 shows the triangle and the question with its buttons, no spinner anywhere in the dock, the footer "… · waiting for your answer", the line under the card "Waiting for your answer", the composer Send; answering makes step 2 spin again

### S3 · Stop and Continue on the same card

- Given: a Plan with a slow step 2 (a delegate_page_explainer call), just approved
- When: the person presses the composer's Stop while step 2 spins, then Continue
- Then: the card ends with "Stopped after step 1 of 2 · stopped" and Continue, step 1 keeps its check and line, no spinner; after Continue the same card shows step 2 spinning then done and "2 of 2 done"; the Conversation shows exactly one Plan card

### S4 · The hand-over

- Given: http://localhost:5174/analyses/new, Describe it
- When: the person describes an analysis, presses Set it up and then Approve plan
- Then: the Editor of the new analysis opens with the Conversation carried over; the Conversation shows one Plan card already running step 1 with its spinner and the line "Opening <name>…" or "Starting step 1…"; no "Stopped", no "Continue the plan" question, no second card; the Plan goes on to its end in that card

### S5 · Stored state

- Given: the Conversation of S3
- When: the person reads it with `GET http://localhost:3000/conversations/:id` (headers X-Organization-Id northgate-health, X-User-Id andy, X-User-Role editor)
- Then: two turns: the stopped one with `plan.reason` "stopped" and the continued one with `plan.continuedFrom` equal to the first turn's id; after a reload of the page the dock still shows one card with "2 of 2 done"

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ui-plan-step-spinner` | S | none | `PlanStep` running draws the dock's spinner in the glyph column; fixture, stories, tests, fidelity |
| `02-web-one-card-per-plan` | M | 02-trace-line/02 | A continued turn renders no card; its progress, stop line, Continue and trace land on the proposing turn's card, also across the hand-over |
| `03-web-feedback-after-approve` | S | 02 | Step 1 spins and the line reads "Starting step 1…" the moment Approve plan is pressed; the hand-over shows no "Stopped" |
| `04-web-asking-state` | S | 02 | The asking step: triangle, inline question, no spinner anywhere, footer "waiting for your answer", trace line "Waiting for your answer", composer Send |
