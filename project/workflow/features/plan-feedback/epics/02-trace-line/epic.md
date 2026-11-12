# Epic 02 · Trace line for every turn

Feature: `plan-feedback` · Status: see `state.json`

## Goal

Every turn of a Conversation shows one quiet collapsible line instead of the working line, the action lines and the "Thought for N s" toggle: while the Assistant works, a spinner and the newest line of its trace (last thinking sentence or last tool line); when the turn ends, "Thought for N s" (no tool ran) or "Worked for N · k steps" (tools ran); opened, the whole trace with every line, its duration and its Open link, grouped under "Step n · <title>" for a Plan turn. The line stays where it is in every state and is closed after a reload.

## Why this is one testable unit

Everything is visible in the dock during and after a real turn, in the browser, with fixed requests; the stored turn (`GET /conversations/:id`) proves what the trace rebuilds after a reload.

## Start

Run in `/home/andres/Helios/titration/.claude/worktrees/plan-feedback`, with the Anthropic key passed as the AppHost parameter (never printed):

```sh
cd apphost && aspire run -- --Assistant:Enabled=true --Parameters:anthropic-api-key <key>
```

Open: http://localhost:5174/analyses, pick an analysis, open its Editor. Ready when: the Aspire dashboard shows web, titration, mcp and assistant healthy, and the Editor shows its blocks with the Ask button in the head.

Requests are typed in a Conversation opened with Ask in the head, then Enter; "wait" means until the composer shows Send again (up to 180 s).

## Scenarios

### S1 · A plain question

- Given: the Editor, a Conversation open
- When: the person asks "What does the pending rate measure?"
- Then: under the question one line with a spinner reads "Connecting…", then "Thinking…" with the last thought in italics on the same line; when the answer arrives the line reads "Thought for N s" with a chevron and no spinner; clicking it opens the reasoning under it; clicking again closes it; no other working line or action line appears

### S2 · A turn with tools

- Given: the Editor
- When: the person asks "Read this analysis and list its blocks with read_analysis"
- Then: while it works, the line shows the spinner and the newest line ("Consulting Read analysis…", then "Read analysis · N blocks"), one line at a time; when the answer arrives the line reads "Worked for N s · 1 step"; opened, it lists the thinking and the tool line with its duration

### S3 · Opened while working, closed after reload

- Given: a tool-using turn in progress
- When: the person opens the line while it runs, then reloads the page after the answer
- Then: while open, new lines append under the header and the spinner stays on the last one; after the reload the turn shows the folded "Worked for N s · k steps" line, closed, which opens to the same lines

### S4 · A Plan's trace grouped by step

- Given: a Plan approved (the Demo Plan of epic 03, or Describe it)
- When: the person opens the line under the Plan card
- Then: the lines are grouped under "Step 1 · <title>", "Step 2 · <title>", in order, the current operation last with the spinner; after reload the same groups appear

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-ui-trace-component` | M | none | `Trace` in `@helios/ui`: folded working, folded done, open; fixture, stories, tests; `WorkingLine` and `Thought` retired |
| `02-web-trace-for-every-turn` | M | 01 | The web composes `Trace` for every turn in place of the working line, the action lines and the thought; labels, reload closed, READMEs; dead components removed |
| `03-web-trace-grouped-by-step` | S | 02 | A Plan turn's trace grouped under "Step n · <title>" from the recorded `plan_step` calls, live and after reload |
