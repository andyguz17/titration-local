# Validation 01 · Capabilities and tool registry

Feature: `assistant-strands-harness` · Epic: `02-assistant-uses-mcp-tools` · Ticket: `01-capabilities-and-tool-registry`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```sh
set ANTHROPIC_API_KEY=test-key-for-validation
pnpm --filter @titration/assistant dev
```

Ready when: `GET http://localhost:3000/health` answers 200.

## Preconditions

- The folder `services/assistant/.agent/skills` does not exist or is empty.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -i http://localhost:3000/capabilities` | 200; body is exactly `{"tools":[],"sources":[],"skills":[]}` (whitespace aside) |
| 2 | Create the folder `services/assistant/.agent/skills/example-skill/` and inside it a file `SKILL.md` with the content `---` / `name: example-skill` / `description: validation sample` / `---` / `# Example` (one item per line). Stop and start the service, wait for health 200, then `curl -s http://localhost:3000/capabilities` | `skills` contains `{"name":"example-skill"}`; `tools` contains no entry named `shell`, `read`, `write`, `edit`, `web_fetch`, `web_search`, `programmatic_tool_caller` or `subagent` |
| 3 | Open `services/assistant/src/conversation/tools/README.md` in a viewer | It states: one file per tool, named after the action catalog, Zod input schema, delegates to a handler, no business logic |
| 4 | `pnpm --filter @titration/assistant test` and read the test names in the output | Both pass and the names include one about a local tool listed with source `local` and one about rejecting a built-in tool |
| 5 | `pnpm --filter @titration/assistant check` and `test:e2e` | Both exit 0 |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
Stop the dev server with Ctrl+C.
Delete services/assistant/.agent/skills/example-skill.
```
