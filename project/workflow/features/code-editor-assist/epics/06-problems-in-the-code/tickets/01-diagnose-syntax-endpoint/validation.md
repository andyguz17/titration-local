# Validation 01 · Diagnose code: syntax in three languages, with the light catalog of views

Feature: `code-editor-assist` · Epic: `06-problems-in-the-code` · Ticket: `01-diagnose-syntax-endpoint`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200.

## Preconditions

- Note one view name V and one of its column names C from `curl -s http://localhost:5562/analyses/views -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"json","code":"{\"a\":}"}'` | last line `200`; `problems` has 1 item with `"kind":"syntax"` and `"line":1` |
| 2 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"python","code":"x = ctx.read(\"a\")\nif len(x) == 0\n    output(\"s\", 1)"}'` | last line `200`; exactly 1 problem; its message contains `Expected` and `found newline`; `"line":2` |
| 3 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"python","code":"x = ctx.read(\"a\")\noutput(\"s\", len(x))"}'` | last line `200`; `problems` is empty |
| 4 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"sql","code":"selec * from V"}'` with V replaced | last line `200`; 1 problem; message `near \"selec\": syntax error`; `"line":1`, `"column":1` |
| 5 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"sql","code":"-- output: x\nselect C from V where C = :service_line"}'` with V and C replaced | last line `200`; `problems` is empty; `"catalog":"available"` |
| 6 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"sql","code":"select cea_nope from V"}'` | last line `200`; 1 problem; message `no such column: cea_nope`; `"column":8` and `"endColumn"` 16 or 17 |
| 7 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/diagnose -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"sql","code":"select 1; select 2"}'` | last line `200`; 1 problem with the message `Only one statement runs` |
| 8 | `curl -s http://localhost:5562/openapi/v1.json | grep -c "DiagnoseCode"` | 1 or more |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing
```
