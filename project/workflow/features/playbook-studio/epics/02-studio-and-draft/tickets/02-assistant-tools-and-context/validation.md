# Validation 02 · The Assistant's studio tools and context

Feature: `playbook-studio` · Epic: `02-studio-and-draft` · Ticket: `02-assistant-tools-and-context`

The validator runs exactly these steps and nothing else. It never opens source code beyond the greps and counts written below, and never investigates a failure.

## Setup

```
The stack of slot 6 is up (the orchestrator starts it with stack.py). Web http://localhost:5774, titration http://localhost:5762, assistant http://localhost:3600.
```

The MCP server of the slot is at http://localhost:5760.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:3600/health` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:5760/health` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/playbook-studio` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

Shell preamble for the stack steps (typed once per shell):

```sh
T=http://localhost:5762; A=http://localhost:3600; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

To call a tool of the MCP server, save this helper as `/tmp/valps22-mcp.py` (it opens a session, calls one tool and prints the result text and whether it is an error):

```python
import json, sys, urllib.request
url = "http://localhost:5760/mcp"
base = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "X-Organization-Id": "northgate-health", "X-User-Id": "maya", "X-User-Role": "editor"}
def post(body, extra=None):
    req = urllib.request.Request(url, json.dumps(body).encode(), {**base, **(extra or {})}, method="POST")
    with urllib.request.urlopen(req) as r:
        text = r.read().decode()
        data = [l[5:].strip() for l in text.splitlines() if l.startswith("data:")]
        return r.headers.get("Mcp-Session-Id"), json.loads(data[-1] if data else text)
sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "valps22", "version": "1"}}})
extra = {"Mcp-Session-Id": sid} if sid else {}
try:
    post({"jsonrpc": "2.0", "method": "notifications/initialized"}, extra)
except Exception:
    pass
_, answer = post({"jsonrpc": "2.0", "id": 2, "method": sys.argv[1], "params": json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}}, extra)
res = answer["result"]
if sys.argv[1] == "tools/list":
    print(json.dumps(res))
else:
    print(json.dumps({"isError": res.get("isError", False), "text": res["content"][0]["text"]}))
```

`M tools/list` below means `python3 /tmp/valps22-mcp.py tools/list`; `M <tool> '<arguments json>'` means `python3 /tmp/valps22-mcp.py tools/call '{"name":"<tool>","arguments":<arguments json>}'`.

## Preconditions

- Three conversations in the assistant service: run `curl -s -X POST $A/conversations "${H[@]}" -d '{"origin":{"path":"/","label":"Start"}}'` three times, each answers 201; note the three `id` values as `C1`, `C2`, `C3`.
- Analysis S, made by the Assistant, in C1: `curl -s -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VALPS22 Pending tests","conversationId":"<C1>","origin":{"kind":"assistant"}}'` → 201, note `id` as S. `curl -s -X PUT $T/analyses/S/page "${H[@]}" -d '{"source":"export default function Page() { return null; }","change":"First draft"}'` → 200.
- Analysis S2 in C2, the same two requests with the title `VALPS22 Second analysis` and `"conversationId":"<C2>"`; note `id` as S2.
- In every command, `<C1>`, `<C2>`, `<C3>`, `<S>`, `<S2>`, `<D…>` are replaced by the ids noted. A turn is sent with `curl -N -s -m 180 -X POST $A/conversations/<id>/turns "${H[@]}" -d '<body>'`; it is over when the stream ends with a `done` event.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `M tools/list > /tmp/valps22-tools.json; python3 -c "import json;t={x['name']:x for x in json.load(open('/tmp/valps22-tools.json'))['tools']};[print(n, bool(t[n]['description']), t[n]['title'].startswith('Titration:'), t[n].get('annotations',{}).get('readOnlyHint')) for n in ['titration_start_playbook_draft','titration_get_playbook_draft','titration_discard_playbook_draft']]"` | Three lines: each `True True`; the last value is `True` for `titration_get_playbook_draft` and `False` for the other two |
| 2 | `M titration_start_playbook_draft '{"conversationId":"<C3>"}'`; note `data.id` as `D3` | `isError` false; the text is JSON whose `data.status` is "draft", `data.name` "New playbook", `data.pieces` has one entry of kind "guide"; `link.path` is `/conversations/<C3>?playbook=<D3>` and `link.label` is "New playbook" |
| 3 | `M titration_start_playbook_draft '{"conversationId":"<C3>"}'` again; then `M titration_start_playbook_draft '{"conversationId":"<C3>-x","analysisId":"valps22-no-such-analysis"}'` | First: `isError` false, `data.started` false, `data.reason` "draft_exists". Second: `isError` false, `data.started` false, `data.reason` "analysis-not-found" |
| 4 | `M titration_get_playbook_draft '{"draftId":"<D3>"}'`; then `M titration_get_playbook_draft '{"draftId":"valps22-no-such-draft"}'` | First: `data.id` D3, `data.name` "New playbook", `data.status` "draft", `data.openQuestions` 0, `link.path` as in step 2. Second: `isError` false, `data.found` false, `data.reason` "draft_not_found" |
| 5 | `M titration_discard_playbook_draft '{"draftId":"<D3>"}'`; the same call again; then `curl -s -o /dev/null -w '%{http_code}' $T/conversations/<C3>/playbook-draft "${H[@]}"` | First: `data.discarded` true and no `link`. Second: `isError` false, `data.discarded` false, `data.reason` "draft_not_found". Then `404` |
| 6 | Turn in C1 (no draft there): body `{"text":"Make a playbook from this analysis","context":{"page":{"path":"/conversations/<C1>","label":"Conversation","kind":"conversation"},"item":{"id":"<S>","kind":"analysis","label":"VALPS22 Pending tests"}}}`, output to `/tmp/valps22-turn1.txt`; `tail -c 300 /tmp/valps22-turn1.txt`; then `curl -s -o /dev/null -w '%{http_code}' $T/conversations/<C1>/playbook-draft "${H[@]}"`; `grep -c 'titration_start_playbook_draft' /tmp/valps22-turn1.txt` (waits up to 180 s) | The stream ends with a `done` event and has no `error` event; then `404` (asking did not start a playbook); then `0` |
| 7 | Start the draft as the web does: `curl -s -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"<C1>","analysisId":"<S>"}'`; note `id` as `D1` | 201; `name` "VALPS22 Pending tests" |
| 8 | Turn in C1: body `{"text":"What is the name of the playbook being made in this conversation? Reply with the name only.","context":{"page":{"path":"/conversations/<C1>","label":"Conversation","kind":"conversation"},"item":{"id":"<D1>","kind":"playbook","label":"VALPS22 Pending tests"}}}`, output to `/tmp/valps22-turn2.txt`; then `curl -s $A/conversations/<C1> "${H[@]}" > /tmp/valps22-c1.json` and read the `answer` of the last turn (waits up to 180 s) | The stream ends with a `done` event and has no `error` event (the item of kind `playbook` is accepted); the answer contains `VALPS22 Pending tests` |
| 9 | Turn in C1: body `{"text":"Discard this playbook draft now. I confirm it: I know the Guide and the working notes are deleted and that it cannot be undone.","context":{"page":{"path":"/conversations/<C1>","label":"Conversation","kind":"conversation"},"item":{"id":"<D1>","kind":"playbook","label":"VALPS22 Pending tests"}}}`; when it is over, `curl -s -o /dev/null -w '%{http_code}' $T/playbook-drafts/<D1> "${H[@]}"`. If that prints `200`, send one more turn with the text `Yes, discard it.` and the same context, wait for it to be over and repeat the request (each turn waits up to 180 s) | After the first or the second turn the request prints `404` |
| 10 | `curl -s -o /dev/null -w '%{http_code}\n' $T/analyses/<S> "${H[@]}"`; `curl -s -o /dev/null -w '%{http_code}\n' $T/conversations/<C1>/playbook-draft "${H[@]}"` | `200` (the analysis stays), `404` |
| 11 | In C2: `curl -s -X POST $T/playbook-drafts "${H[@]}" -d '{"conversationId":"<C2>","analysisId":"<S2>"}'` → note `id` as `D2`. Send one turn in C2 with the text `Reply with the single word ready.` and the context `{"page":{"path":"/conversations/<C2>","label":"Conversation","kind":"conversation"}}`, wait until it is over. Then `curl -s -o /dev/null -w '%{http_code}\n' -X POST $A/conversations/delete "${H[@]}" -d '{"ids":["<C2>"]}'`; then, repeating every second for at most 20 s until it changes, `curl -s -o /dev/null -w '%{http_code}\n' $T/playbook-drafts/<D2> "${H[@]}"` | The start is 201; the delete answers a 2xx code; the last request prints `404` within 20 s (the draft went with its conversation) |
| 12 | Offline: `f=services/assistant/.agent/skills/product/playbook-studio/SKILL.md; test -f $f && wc -l < $f; head -6 $f` | A number below `150`; the head shows `name: playbook-studio`, a `description:` line and `kind: product` between `---` lines |
| 13 | Offline: `for t in titration_get_playbook_draft titration_discard_playbook_draft Publish 'Save as playbook' 'New playbook'; do printf '%s ' "$t"; grep -cF -- "$t" services/assistant/.agent/skills/product/playbook-studio/SKILL.md; done` | Every line ends with a number of `1` or more |
| 14 | Offline: `sed -n '1,/^---$/{/^tools:/p}' services/assistant/.agent/agents/assistant.md \| tr ',' '\n' \| grep -c 'titration_get_playbook_draft\|titration_discard_playbook_draft'`; `awk 'NR==1,/^# /' services/assistant/.agent/agents/assistant.md \| grep -c 'titration_start_playbook_draft'`; `grep -c 'playbook-studio' services/assistant/.agent/README.md`; `grep -c 'titration_start_playbook_draft\|titration_get_playbook_draft\|titration_discard_playbook_draft' services/mcp/README.md` | `2`; `0`; `1` or more; `1` or more |
| 15 | Offline: `pnpm --filter @titration/assistant test 2>&1 \| grep -E 'Tests \|Test Files \|failed' \| tail -5` | A summary line with no `failed` |
| 16 | Offline: `pnpm --filter @titration/mcp test 2>&1 \| grep -E 'Passed!\|Failed!' \| tail -5` | Only `Passed!` lines, no `Failed!` |
| 17 | `curl -s $A/capabilities "${H[@]}" > /tmp/valps22-cap.json; python3 -c "import json;a=json.load(open('/tmp/valps22-cap.json'))['agents'][0]['tools'];print('titration_get_playbook_draft' in a['fixed'], 'titration_discard_playbook_draft' in a['fixed'], 'titration_start_playbook_draft' in a['fixed'])"` | `True True False` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -X POST $T/playbook-drafts/delete-by-conversation "${H[@]}" -d '{"conversationIds":["<C1>","<C2>","<C3>"]}'
curl -s -X DELETE $T/analyses/<S> "${H[@]}"; curl -s -X DELETE $T/analyses/<S2> "${H[@]}"
curl -s -X POST $A/conversations/delete "${H[@]}" -d '{"ids":["<C1>","<C3>"]}'
rm -f /tmp/valps22-*
```

(C2 was deleted in step 11; S2 may already be gone with it, and its `DELETE` is then a harmless 404.)
