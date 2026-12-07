# Validation 04 · Links to things of the product, and saying what the data cannot answer

Feature: `conversation-page` · Epic: `02-assistant-in-a-conversation` · Ticket: `04-prompt-links-and-limits`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own conversations.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

## Preconditions

- No data is needed beforehand: the steps create up to three conversations of their own.
- `CID1`, `CID2` and `CID3` are ids the steps tell you to note. Type each id literally in place of its name in the commands; do not use shell variables.
- Steps that read a stream allow up to 5 minutes (`--max-time 300`); `curl` writes the stream to a file under `/tmp` and the same command prints its event names. What the Assistant says is its own judgement: judge only the structure each step lists (event names, the stored status, whether the answer holds a Markdown link `[words](address)` and how its address starts), never a sentence.
- Step 8 runs in `/home/andres/Helios/titration/.claude/worktrees/conversation-page`.

## Commands

C1, create a conversation:

```sh
curl -s -w '\n%{http_code}\n' -X POST http://localhost:3300/conversations -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"origin":{"path":"/","label":"Conversation"}}'
```

C2, a question the data may not be able to answer:

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t04-a.txt -X POST http://localhost:3300/conversations/CID1/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"Which collectors have the most contaminated blood cultures?","context":{"page":{"path":"/conversations/CID1","label":"Conversation","kind":"conversation"}}}'; grep '^event: ' /tmp/cp-e02-t04-a.txt | uniq -c
```

C3, its stored turn:

```sh
curl -s http://localhost:3300/conversations/CID1 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "
import json,re,sys
t=json.load(sys.stdin)['turns'][-1]
links=re.findall(r'\[[^\]]+\]\(([^)\s]+)\)', t['answer'])
inside=[l for l in links if l.startswith('/')]
other=[l for l in links if not l.startswith('/') and not l.startswith('http://') and not l.startswith('https://')]
print(t['status'], '| waitingFor', t['waitingFor'], '| answer length', len(t['answer']), '| links inside the product', len(inside), inside, '| wrong addresses', other)"
```

C4, the same question in a second conversation (only when step 3 says so):

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t04-b.txt -X POST http://localhost:3300/conversations/CID2/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"Which collectors have the most contaminated blood cultures?","context":{"page":{"path":"/conversations/CID2","label":"Conversation","kind":"conversation"}}}'; grep '^event: ' /tmp/cp-e02-t04-b.txt | uniq -c; curl -s http://localhost:3300/conversations/CID2 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "
import json,re,sys
t=json.load(sys.stdin)['turns'][-1]
links=re.findall(r'\[[^\]]+\]\(([^)\s]+)\)', t['answer'])
inside=[l for l in links if l.startswith('/')]
other=[l for l in links if not l.startswith('/') and not l.startswith('http://') and not l.startswith('https://')]
print(t['status'], '| waitingFor', t['waitingFor'], '| answer length', len(t['answer']), '| links inside the product', len(inside), inside, '| wrong addresses', other)"
```

C5, a question about things the product has:

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t04-c.txt -X POST http://localhost:3300/conversations/CID3/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"What data do we receive and how fresh is it?","context":{"page":{"path":"/conversations/CID3","label":"Conversation","kind":"conversation"}}}'; grep '^event: ' /tmp/cp-e02-t04-c.txt | uniq -c
```

C6, its stored turn:

```sh
curl -s http://localhost:3300/conversations/CID3 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "
import json,re,sys
t=json.load(sys.stdin)['turns'][-1]
links=re.findall(r'\[[^\]]+\]\(([^)\s]+)\)', t['answer'])
inside=[l for l in links if l.startswith('/')]
other=[l for l in links if not l.startswith('/') and not l.startswith('http://') and not l.startswith('https://')]
print(t['status'], '| links inside the product', len(inside), inside, '| wrong addresses', other)"
```

C7, the service's tests of what the Assistant is told:

```sh
env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs pnpm --filter @titration/assistant exec vitest run src/conversation/infrastructure/agent-knowledge-files.spec.ts src/conversation/infrastructure/prompt-flag-files.spec.ts src/conversation/tools 2>&1 | grep -E 'Tests +' | tail -1
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run C1; note the `id` as `CID1` | The last line is `201` and the body has an `id` |
| 2 | Run C2 | `event: turn` is first; the last line is `event: done`; no line reads `event: question`, `event: paused`, `event: confirm` or `event: error` |
| 3 | Run C3 | The line starts with `answered \| waitingFor None`; `answer length` is greater than 0; `wrong addresses []`. If `links inside the product` is 1 or more, go to step 5. If it is 0, do step 4 |
| 4 | Only when step 3 printed `links inside the product 0`: run C1, note the `id` as `CID2`, run C4 | The events as in step 2; the last line starts with `answered \| waitingFor None`, has `links inside the product` 1 or more with every address starting with `/`, and `wrong addresses []` |
| 5 | Run C1; note the `id` as `CID3` | The last line is `201` and the body has an `id` |
| 6 | Run C5 | `event: turn` is first; no `event: error`; the last line is `event: done` or `event: paused` |
| 7 | Run C6 | `wrong addresses []`; every address listed after `links inside the product` starts with `/` (the list may be empty) |
| 8 | Run C7 | One line with `passed` and a count of 1 or more, and no `failed` |

In the table `\|` stands for the character `|` of the printed line.

## Pass

Every step's "Expect" matched (step 4 counts only when step 3 sent you to it).

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. These are failures: the question of step 2 answered with a question to the person (`event: question`, `event: paused`, or a stored status `waiting`); an answer with no link inside the product in step 3 and again in step 4; a link whose address neither starts with `/` nor is a full `http` or `https` address. The wording of an answer, what it says is missing and what it offers are never a reason to fail.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (conversations cannot be deleted yet; the ones created here stay on the slot's volume)
```
