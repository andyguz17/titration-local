# Validation 02 · Format code: the use case and its endpoint

Feature: `code-editor-assist` · Epic: `02-code-service-format` · Ticket: `02-format-endpoint`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5562/analyses -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator"` prints 200.

## Preconditions

- none

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/format -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"json","code":"{\"schemaVersion\":1,\"kind\":\"line\",\"n\":1.0}"}'` | last line `200`; the `code` value, once unescaped, is five lines `{`, `  "schemaVersion": 1,`, `  "kind": "line",`, `  "n": 1.0`, `}`; `"changed":true` |
| 2 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/format -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"sql","code":"-- output: pending\nselect * from v_pending_at_discharge where discharge_ts >= :period_start and discharge_ts < :period_end -- keep\nand (:service_line = \u0027all\u0027 or service_line = :service_line)"}'` | last line `200`; `code` starts with `-- output: pending\n`; contains `:period_start`, `:period_end`, `:service_line` and `-- keep`; contains at least four `\n` |
| 3 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/format -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"python","code":"x=ctx.read( \"a\" )\noutput(\"s\",{\"n\":len(x)})"}'` | last line `200`; `code` starts with `x = ctx.read(\"a\")` |
| 4 | Send the `code` value returned by step 1 again as the `code` of a new request with `"language":"json"` | last line `200`; `"changed":false`; `code` identical to what was sent |
| 5 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/format -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"json","code":"{\"a\":}"}'` | last line `422`; body contains `syntax_error` and `"line":1` |
| 6 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/format -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"python","code":"def f(:"}'` then `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/format -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"sql","code":"select (1"}'` | both end with `422` and contain `syntax_error` |
| 7 | `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/format -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"markdown","code":"# a"}'` | last line `400`; body contains `unsupported_language` |
| 8 | `python3 -c "import json;print(json.dumps({'language':'python','code':'x = 1\\n'*30000}))" > /tmp/cea-big.json && curl -s -o /dev/null -w "%{http_code}" -X POST http://localhost:5562/code/format -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d @/tmp/cea-big.json` | `400` |
| 9 | `curl -s http://localhost:5562/openapi/v1.json | grep -c "FormatCode"` | 1 or more |
| 10 | `grep -c "weekly_secret_marker" /home/andres/Helios/titration/.claude/workflow/features/code-editor-assist/stack.log` after running `curl -s -w "\n%{http_code}" -X POST http://localhost:5562/code/format -H "X-Organization-Id: northgate-health" -H "X-User-Id: validator" -H "Content-Type: application/json" -d '{"language":"python","code":"weekly_secret_marker=1"}'` | the request answers `200` and the grep prints `0` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
rm -f /tmp/cea-big.json
```
