# Epic 04 · Delete an analysis through the Assistant

Feature: `analysis-delete` · Status: see `state.json`

## Goal

A person asks the Assistant "Delete this analysis." The Assistant states one plan that names the analysis and what goes with it, asks for one confirmation in the Conversation, and only then deletes; the page lands on the library. For a published analysis it explains that it is deprecated first and proposes one plan with two steps, Deprecate then Delete. When the service refuses, it says the service's sentence.

## Why this is one testable unit

A person does it in the Assistant panel of the web: one sentence typed, one plan read, one confirmation, and the analysis is gone from the library.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py analysis-delete up
```

Open: `http://localhost:5374/analyses`. Ready when: the library lists its analyses and the Assistant panel opens.

## Scenarios

### S1 · A draft: one plan, one confirmation, gone

- Given: a draft named "Delete me with the Assistant" is open in the web.
- When: the person asks the Assistant "Delete this analysis." and approves the plan.
- Then: before approving, the Conversation shows a plan that names "Delete me with the Assistant" and says it cannot be undone, and the analysis still exists. After approving, the Assistant answers that it deleted it, the page shows the library, and the analysis is not listed.

### S2 · A published analysis: deprecate, then delete

- Given: the sample "Tests Pending at Discharge" (Published) is open.
- When: the person asks "Delete this analysis." and then rejects the plan.
- Then: the Assistant says a published analysis is deprecated first and shows one plan with two steps, Deprecate and Delete. After rejecting, the analysis is still Published.

### S3 · The Assistant no longer says it cannot

- Given: any analysis is open.
- When: the person asks "Can you delete an analysis?"
- Then: the answer says yes and how (a plan and a confirmation; a published one is deprecated first). It does not say that analyses are never deleted.

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-mcp-tools` | M | `02-service/02-delete-analysis` | `titration_preview_delete_analysis` and `titration_delete_analysis` |
| `02-assistant-instructions` | M | `04-assistant/01-mcp-tools`, `03-by-hand/03-deleted-while-open` | The Assistant's instructions and knowledge files |
