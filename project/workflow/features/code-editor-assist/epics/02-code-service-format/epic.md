# Epic 02 · The code service formats JSON, SQL and Python

Feature: `code-editor-assist` · Status: see `state.json`

## Goal

The titration service answers a request to format code in the three languages the editor writes, with one deterministic result, from tools pinned in their own environment.

## Why this is one testable unit

A person sends one request with a line of code and reads the formatted answer, or the reason it could not be formatted. Nothing but the service is involved.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py code-editor-assist up
```

Run it from the worktree `/home/andres/Helios/titration/.claude/worktrees/code-editor-assist`. Open: http://localhost:5562. Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200.

## Scenarios

### S1 · A one-line chart spec comes back laid out

- Given: the stack is up
- When: the person runs `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/format -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"json","code":"{\"schemaVersion\":1,\"kind\":\"line\",\"id\":\"t\"}"}'`
- Then: status 200 and a `code` of five lines: `{`, three lines indented by two spaces, `}`; `changed` is true

### S2 · SQL and Python are formatted without changing what they say

- Given: the stack is up
- When: the person sends the SQL `-- output: pending\nselect * from v where a = :period_start and b = 1` and the Python `x=ctx.read( "a" )\noutput("s",{"n":len(x)})`
- Then: both answer 200; the SQL still starts with the line `-- output: pending`, still contains `:period_start`, and spans more than two lines; the Python reads `x = ctx.read("a")` on its first line

### S3 · Broken code is refused with the reason

- Given: the stack is up
- When: the person sends the Python `def f(:`
- Then: status 422 with the code `syntax_error`, a message and line 1; no formatted code

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-code-tools-environment` | L | `01-design-fold/01-code-service-adr` | Ruff and sqlparse pinned in their own environment, a runner with its own limits, wired in image, Aspire and tests |
| `02-format-endpoint` | M | `02-code-service-format/01-code-tools-environment` | POST /code/format for json, sql and python |
