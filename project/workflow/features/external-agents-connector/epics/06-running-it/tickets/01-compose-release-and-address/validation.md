# Validation

The validator runs exactly these steps. The stack of slot 3 and the connector at http://localhost:3320 are up; KEY is given by the orchestrator. Call a tool with:

`npx -y @modelcontextprotocol/inspector --cli http://localhost:3320/mcp --transport http --header "Authorization: Bearer $KEY" --method tools/call --tool-name <tool> --tool-arg '<name>=<json>'`

The steps of this ticket are in `/home/andres/Helios/titration/.claude/workflow/features/external-agents-connector/end-to-end.md`, written by the orchestrator before the validation phase.

## Pass

Every step's "Expect" matched.

## Fail

Report the first failing step as `step N: observed <x>, expected <y>`.
