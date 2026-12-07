# Validation 01 · The conversation as a page kind

Feature: `conversation-page` · Epic: `02-assistant-in-a-conversation` · Ticket: `01-conversation-page-kind`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own conversations.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

## Preconditions

- No data is needed beforehand: the steps create two conversations of their own.
- `CID1` and `CID2` are ids the steps tell you to note. Type each id literally in place of `CID1` or `CID2` in the commands that follow; do not use shell variables.
- Steps that read a stream allow up to 5 minutes (`--max-time 300`); `curl` writes the stream to a file under `/tmp` and the same command prints its event names. Judge only what the step lists, never what the Assistant wrote.
- Steps 13 and 14 run in `/home/andres/Helios/titration/.claude/worktrees/conversation-page`.

## Commands

C1, create a conversation:

```sh
curl -s -w '\n%{http_code}\n' -X POST http://localhost:3300/conversations -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"origin":{"path":"/","label":"Conversation"}}'
```

C2, a turn from the conversation:

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t01-a.txt -X POST http://localhost:3300/conversations/CID1/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"How many patients do we have?","context":{"page":{"path":"/conversations/CID1","label":"Conversation","kind":"conversation"}}}'; grep '^event: ' /tmp/cp-e02-t01-a.txt | uniq -c
```

C3, the stored conversation:

```sh
curl -s http://localhost:3300/conversations/CID1 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; d=json.load(sys.stdin); print(len(d['turns']), d['turns'][0]['context']['page']['kind'])"
```

C4, the same turn with the kind `home`:

```sh
curl -s -w '\n%{http_code}\n' -X POST http://localhost:3300/conversations/CID1/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"How many patients do we have?","context":{"page":{"path":"/conversations/CID1","label":"Conversation","kind":"home"}}}'
```

C5, the catalog of the kind `home`:

```sh
curl -s -w '\n%{http_code}\n' 'http://localhost:3300/catalog?page=home' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor'
```

C6, the catalog of a conversation for an editor:

```sh
curl -s 'http://localhost:3300/catalog?page=conversation' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; c=json.load(sys.stdin)['commands']; print(sorted((x['name'],x['policy']) for x in c if x['name'] in ('attention','fresh','re-run','open','explain')))"
```

C7, the same for a viewer:

```sh
curl -s 'http://localhost:3300/catalog?page=conversation' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: viewer' | python3 -c "import json,sys; c=json.load(sys.stdin)['commands']; print(sorted(x['name'] for x in c if x['name'] in ('attention','fresh','re-run','open','explain')))"
```

C8, the commands tied to a row that needs the person:

```sh
curl -s 'http://localhost:3300/catalog?page=conversation&selection=attention-row' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; c=json.load(sys.stdin)['commands']; print([x['name'] for x in c if x['name'] in ('what-is-this','why-needs-me','what-can-i-do')])"
```

C9, the catalog of another page:

```sh
curl -s 'http://localhost:3300/catalog?page=analysis-editor' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; c=json.load(sys.stdin)['commands']; print([x['name'] for x in c if x['name'] in ('attention','fresh','re-run','open')])"
```

C10, a command that was Home's, run from a conversation:

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t01-b.txt -X POST http://localhost:3300/conversations/CID2/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"Is the data fresh?","context":{"page":{"path":"/conversations/CID2","label":"Conversation","kind":"conversation"}},"command":{"name":"fresh"}}'; grep -A1 '^event: command' /tmp/cp-e02-t01-b.txt; grep '^event: ' /tmp/cp-e02-t01-b.txt | uniq -c
```

C11, the page guides:

```sh
curl -s http://localhost:3300/capabilities | python3 -c "import json,sys; s=json.load(sys.stdin)['skills']; print(sorted(x['id'] for x in s if x['id'] in ('page-home','page-conversation')))"
```

C12, the service's tests of the page kinds and the turn log:

```sh
env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/assistant exec vitest run src/conversation/catalog-command.spec.ts src/conversation/send-turn 2>&1 | grep -E 'Tests +' | tail -1
```
C13, the web still builds its types:

```sh
env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/web check > /tmp/cp-e02-t01-web.txt 2>&1 && echo CHECK-OK; tail -3 /tmp/cp-e02-t01-web.txt
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run C1; note the `id` of the body as `CID1` | The last line is `201`; the body has `id`, and `origin` with `path` `/` and `label` `Conversation` |
| 2 | Run C2 | The first line printed is `event: turn` (count 1); no line reads `event: error`; the last line is `event: done` or `event: paused` |
| 3 | Run C3 | `1 conversation` |
| 4 | Run C4 | The last line is `400`; the body has `"code":"invalid_body"`; its `message` contains `conversation` and contains no `home,` |
| 5 | Run C3 again | Still `1 conversation` (the refused turn stored nothing) |
| 6 | Run C5 | The last line is `400`; the body has `"code":"invalid_query"`; its `message` contains `conversation` and contains no `home,` |
| 7 | Run C6 | `[('attention', 'answers'), ('explain', 'answers'), ('fresh', 'answers'), ('open', 'does'), ('re-run', 'proposes')]` |
| 8 | Run C7 | `['attention', 'explain', 'fresh', 'open']` |
| 9 | Run C8 | `['what-is-this', 'why-needs-me', 'what-can-i-do']` |
| 10 | Run C9 | `[]` |
| 11 | Run C1 again; note the `id` as `CID2`; run C10 | C1 ends with `201`. C10 prints `event: command` followed by a `data:` line that contains `"name":"fresh"` and `"policy":"answers"`; in the list of events `event: turn` is first and `event: command` second; no `event: error`; the last line is `event: done` or `event: paused` |
| 12 | Run C11 | `['page-conversation']` |
| 13 | Run C12 | One line with `passed` and a count of 1 or more, and no `failed` |
| 14 | Run C13 | The first line printed is `CHECK-OK`; no line contains `error TS` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. A stream that ends with `event: error`, or a 4xx or 5xx answer where a stream is expected, is a failure.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (conversations cannot be deleted yet; the two created here stay on the slot's volume)
```
