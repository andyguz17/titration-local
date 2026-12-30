# Validation 01 · The service and its door

Feature: `external-agents-connector` · Epic: `01-door` · Ticket: `01-service-and-door`

## Setup

```
The connector of slot 3 is up at http://localhost:3320 (the orchestrator starts it). KEY is the key the orchestrator gives.
```

Ready when: GET http://localhost:3320/health answers 200.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | GET /health | 200, `service` is `titration-connector`, `keys` is 1 or more |
| 2 | POST /mcp with an MCP `initialize` body and no Authorization | 401 |
| 3 | The same with `Authorization: Bearer wrong` | 401, the same body as step 2 |
| 4 | `npx -y @modelcontextprotocol/inspector --cli http://localhost:3320/mcp --transport http --header "Authorization: Bearer $KEY" --method tools/list` | lists `guide` and the other tools of the brief; none starts with `titration_` or `hfs_` |
| 5 | The same with `--method tools/call --tool-name guide --tool-arg 'subjects=["analysis"]'` | `summary`, and `data.guides[0].code` of 12 characters |
| 6 | Step 3 of the valid call with the header `Origin: https://evil.example` (curl) | 403 |

## Pass

Every step's "Expect" matched.

## Fail

Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
nothing
```
