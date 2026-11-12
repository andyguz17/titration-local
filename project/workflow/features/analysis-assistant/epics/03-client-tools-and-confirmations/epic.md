# Epic 03 · Client tools and confirmations

Feature: `analysis-assistant` · Status: see `state.json`

## Goal

The Assistant can act in the page and ask before changing anything, through one mechanism: pause and resume. The web declares on every turn the client tools the current page offers; when the model calls one, the turn pauses, the page runs it and resumes the turn with the result. A confirmation is the same pause: the Assistant states the plan in one sentence, the Conversation shows Accept and Reject, and a typed yes or no also answers. The Shell gives two client tools everywhere, describe the page and navigate, so from Home the Assistant can open an analysis and continue with that page's tools in the same turn. Every finished tool leaves a line in the Conversation, and when a tool changed data the page re-reads what it shows. ADR 0018 is amended and ADR 0020 records the architecture.

## Why this is one testable unit

Observable from the browser (the Accept and Reject card, the "Working in the page…" line, the navigation happening) and from curl (`tool.client`, `confirm` and `paused` events, the resume endpoint, the turn's `waiting` status in `GET /conversations/:id`). The sample client tool and the Shell tools need no Analysis code.

## Start

Same servers as epic 01 (`titration-pg-validate`, `assistant-pg-validate`, `titration-hfs-validate`, titration on 5162, assistant on 3010, web on 5184 with `VITE_ASSISTANT_ENABLED=true`). Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`; `ANTHROPIC_API_KEY` inherited by the Assistant's terminal.

Open: http://localhost:5184. Ready when: the Shell shows and `curl -s http://localhost:3010/health` answers 200 with `"database":"available"`.

`H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.

## Scenarios

### S1 · A client tool pauses and resumes

- Given: a new conversation on Home
- When: the person sends "Describe this page using the page tool, then tell me in one sentence what you see"
- Then: the working line reads "Working in the page…" for a moment, then the answer; `GET /conversations/:id` shows a step named `describe_page` with a `line` "Read the page Home"

### S2 · Navigate from Home

- Given: a new conversation on Home
- When: the person sends "Open the analysis Pending by weekday"
- Then: the browser navigates to `/analyses/pending-by-weekday/editor` without a reload; the Conversation stays open; the chip now reads "On Pending by weekday · Editor"; the turn's steps include `navigate` with the line "Opened Pending by weekday · Editor"

### S3 · Accept a plan

- Given: a new conversation on Home
- When: the person sends "Ask me for confirmation of this plan: say hello" 
- Then: a card with a dashed border shows the plan sentence with the buttons Reject and Accept; the composer shows "Waiting for your answer"; pressing Accept resumes the turn and the answer arrives; `GET /conversations/:id` shows the turn `answered` with a step `confirm_plan` whose `decision` is `accept`

### S4 · Reject, or answer by typing

- Given: S3 repeated
- When: the person types "no" and presses Enter instead of pressing a button
- Then: the card shows "Rejected"; the Assistant answers that nothing changed; the step's `decision` is `reject`

### S5 · The page did not answer

- Given: a turn waiting on a client tool (with curl: a turn whose `context.clientTools` declares a tool the page does not run, then `GET /conversations/:id` shows `"status":"waiting"`)
- When: a new turn is sent to the same conversation
- Then: the waiting turn ends with `"status":"abandoned"` and the text "The page did not answer"; the new turn answers normally

### S6 · Reload while waiting

- Given: the card of S3 on screen
- When: the person reloads the browser and reopens the Conversation
- Then: the card with Reject and Accept is still there and pressing Accept completes the turn

### S7 · The decisions are written

- Given: the branch
- When: the person opens `docs/decisions/0018-assistant-contract.md` and `docs/decisions/0020-assistant-skills-agents-and-client-tools.md`
- Then: 0018 is marked Amended and describes `context.clientTools`, `tool.client`, `confirm`, `paused` and the resume endpoint; 0020 is Accepted and `docs/decisions/README.md` lists it; 0016 says it is superseded in part by 0020

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-client-tool-pause-and-resume` | L | epic 01 ticket 01 | `context.clientTools`, `tool.client` and `paused` events, the resume endpoint, `waiting` and `abandoned` statuses |
| `02-confirmation-as-a-pause` | M | 01 | `confirm_plan` tool, `confirm` event, accept and reject through resume, typed yes and no |
| `03-web-client-tool-registry-and-action-lines` | M | 02 | Registry, resume calls, "Working in the page…", the Accept and Reject card, action lines, re-read after writes, reload while waiting |
| `04-shell-describe-page-and-navigate` | M | 03 | `describe_page` and `navigate` registered by the Shell on every page |
| `05-decision-records` | S | 02 | ADR 0018 amended, ADR 0020 written, ADR 0016 superseded in part, README index |
