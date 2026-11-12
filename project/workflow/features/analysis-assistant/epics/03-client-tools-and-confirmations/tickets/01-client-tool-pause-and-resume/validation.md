# Validation 01 · Client tools: pause and resume

Feature: `analysis-assistant` · Epic: `03-client-tools-and-confirmations` · Ticket: `01-client-tool-pause-and-resume`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Run in `/home/andres/Helios/titration/.claude/worktrees/analysis-assistant`. `ANTHROPIC_API_KEY` must already be set in the Assistant's terminal (inherit it; never print it).

```sh
docker run --name assistant-pg-validate -e POSTGRES_PASSWORD=assistant -e POSTGRES_DB=assistant -p 5488:5432 -d postgres:17
pnpm install --frozen-lockfile
PORT=3010 ASSISTANT_DATABASE_URL=postgresql://postgres:assistant@localhost:5488/assistant pnpm --filter @titration/assistant dev
```

Third command in the background. Ready when: `curl -s http://localhost:3010/health` answers 200 with `"database":"available"` and `"configured":true`.

## Preconditions

- Ports 5488 and 3010 free.
- `H` means `-H "X-Organization-Id: northgate-health" -H "X-User-Id: andy" -H "X-User-Role: editor" -H "Content-Type: application/json"`.
- `CT` means `{"page":{"path":"/","label":"Home","kind":"home"},"clientTools":[{"name":"echo_page","description":"Echoes a text from the page","inputSchema":{"type":"object","properties":{"text":{"type":"string"}},"required":["text"]}}]}`.
- `U` means `http://localhost:3010/conversations/val-ct`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `pnpm --filter @titration/assistant check` then `pnpm --filter @titration/assistant test --reporter=verbose` | Both exit 0; passing tests with titles containing `paused`, `resume`, `abandoned` and `409` |
| 2 | `curl -s -N -X POST $U/turns $H -d '{"text":"Call the client tool echo_page with the text hello and repeat exactly what it returns.","context":'"$CT"'}' \| tee /tmp/ct1.txt` | The file has `event: tool.client` whose `data:` contains `"name":"echo_page"` and `"text":"hello"`, and ends with `event: paused` whose data contains `"reason":"client-tool"` |
| 3 | `curl -s $U $H` | The latest turn has `"status":"waiting"` and `waitingFor` with `"kind":"client-tool"`, `"name":"echo_page"` and a `callId`; note the turn id as `T` and the callId as `K` |
| 4 | `curl -s -o /dev/null -w "%{http_code}" -X POST $U/turns/$T/resume $H -d '{"callId":"wrong","result":{},"context":'"$CT"'}'` | `409` |
| 5 | `curl -s -N -X POST $U/turns/$T/resume $H -d '{"callId":"'"$K"'","result":{"echoed":"hello from the page"},"context":'"$CT"'}' \| tee /tmp/ct2.txt` | The first `event:` line is `tool.finished` with `"name":"echo_page"`; the file ends with `event: done` and `"status":"answered"`; the answer text contains `hello from the page` |
| 6 | `curl -s -o /dev/null -w "%{http_code}" -X POST $U/turns/$T/resume $H -d '{"callId":"'"$K"'","result":{},"context":'"$CT"'}'` | `409` |
| 7 | `curl -s -N -X POST $U/turns $H -d '{"text":"Call echo_page with the text again.","context":'"$CT"'}'` | Ends with `event: paused` |
| 8 | `curl -s -N -X POST $U/turns $H -d '{"text":"Say hello in one word, no tools.","context":'"$CT"'}'` then `curl -s $U $H` | The second-to-last turn has `"status":"abandoned"` and its text contains `The page did not answer`; the last turn is `answered` |
| 9 | `curl -s -o /dev/null -w "%{http_code}" -X POST $U/turns $H -d '{"text":"hi","context":{"page":{"path":"/","label":"Home","kind":"home"},"clientTools":[{"name":"search_tools","description":"x","inputSchema":{"type":"object"}}]}}'` | `400` |
| 10 | `curl -s -N -X POST $U/turns $H -d '{"text":"Call echo_page with the text stop me.","context":'"$CT"'}'`; then `curl -s $U $H` to get the waiting turn id `T2`; then `curl -s -X POST $U/turns/$T2/stop $H`; then `curl -s $U $H` | The turn `T2` has `"status":"stopped"` |
| 11 | Read the assistant terminal output since step 2 | Lines with `callId` for the pause and the resume; no line contains `hello from the page` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
# stop the dev server
docker rm -f assistant-pg-validate
```
