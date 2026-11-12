# Epic 03 · Home commands and re-run

Feature: `home-assistant-actions` · Status: see `state.json`

## Goal

Typing `/` in a Conversation on Home lists the Home commands grouped by policy. Asking for a re-run of a failed scheduled run produces a Plan; nothing runs until the person approves it.

## Why this is one testable unit

The slash menu is read on the screen; the re-run is checked by counting the runs of the analysis before and after approving.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py home-assistant-actions up
```

Open: http://localhost:5574. Ready when: Home shows the greeting and the data line.

## Scenarios

### S1 · Slash menu on Home

- Given: the Conversation opened from Home
- When: the person types `/`
- Then: the menu shows "Answers here" with `/attention`, `/fresh`, `/explain`; "Proposes in the page" with `/re-run`; "Does now" with `/open`

### S2 · Re-run waits for approval

- Given: a "Run failed" row of Pending Tests · Riverside, the Conversation opened from its Ask icon
- When: the person sends "Re-run it"
- Then: a Plan appears with its approve button; the Runs list of the analysis has no new run yet

### S3 · Approved re-run happens

- Given: S2
- When: the person approves the Plan
- Then: within three minutes the Runs list of the analysis has one more run, and the Assistant says how it ended

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-home-catalog-commands` | S | none | Home commands in the catalog |
| `02-page-home-guide` | S | `01-home-tools/02-mcp-list-attention`, `01-home-tools/03-mcp-describe-sources` | The Assistant's guide for Home |
