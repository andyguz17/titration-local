# Epic 02 · Tool failure reasons

Feature: `assistant-context-and-tools` · Status: see `state.json`

## Goal

When a tool step fails, the line in the Conversation says why, for the Assistant and for the Block author, instead of the single generic "The tool reported an error". The model also gets the reason, so an agent that asks for a tool it does not have is told to use its own list instead of repeating the call, and the log records which tool, which agent and why (issue #40; the earlier-turn failure itself was fixed by commit e174fc99).

## Why this is one testable unit

The entry points are the Conversation in the Assistant dock and the Assistant's log. A person reads the failed lines and the log lines; the exact phrases per case are also shown by a named test run whose output is a list of sentences.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py assistant-context-and-tools up
```

Open: http://localhost:5374. Ready when: the Home page shows the Northgate Health sidebar and `curl http://localhost:3200/health` answers 200.

## Scenarios

### S1 · Each kind of failure has its own sentence

- Given: the worktree `/home/andres/Helios/titration/.claude/worktrees/assistant-context-and-tools`
- When: the person runs `pnpm --filter @titration/assistant exec vitest run src/conversation/infrastructure/strands-event-mapper.spec.ts --reporter=verbose`
- Then: the run passes and lists a test per case under "failed step reason": a tool the agent does not have reads "<tool> is not available to the Block author" (or "to the Assistant"), a refusal keeps its own text, a service error shows the service's message, and only a failure with no text reads "The tool reported an error"

### S2 · A tool found earlier still works in the next turn

- Given: the web is open on an analysis Editor at http://localhost:5374 with a new Conversation
- When: the person sends "Which SQL views can I query? List five" and, when it has answered, sends "List five more"
- Then: both turns answer with view names; no step line in the second turn reads "The tool reported an error"

### S3 · Failed lines in real use carry a reason

- Given: the Conversations created during scenarios of this feature
- When: the person looks at any failed step line (in the Assistant's steps or under "Block author") and at the Assistant's log lines `assistant.tool` with outcome failed (Aspire dashboard http://localhost:15394, resource assistant)
- Then: each failed line states a reason; each failed log line has the tool name, the agent and the reason; if none failed, the scenario passes on S1

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-failed-step-keeps-reason` | M | none | The failed step carries the real reason: phrase per case, log with tool, agent and reason, README |
| `02-unavailable-tool-guidance` | S | `02-tool-failure-reasons/01-failed-step-keeps-reason` | The model is told the tool is not in its list; Block author instructions; ADR 0020 amendment |
