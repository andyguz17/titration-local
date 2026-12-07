# Validation 02 · The four starters of Start

Feature: `conversation-page` · Epic: `02-assistant-in-a-conversation` · Ticket: `02-start-starters`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. The whole feature is implemented and other validators run at the same time: create and use only your own conversations.

## Setup

```
The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

## Preconditions

- No data is needed beforehand: the steps create five conversations of their own.
- `CID1` to `CID5` are ids the steps tell you to note. Type each id literally in place of its name in the commands; do not use shell variables.
- Steps that read a stream allow up to 5 minutes (`--max-time 300`); `curl` writes the stream to a file under `/tmp` and the same command prints its event names. Judge only what the step lists, never what the Assistant wrote. A turn that ends with `event: paused` (the Assistant asked something or proposed a Plan) is as good as one that ends with `event: done`.

## Commands

C1, the starters for an editor:

```sh
curl -s 'http://localhost:3300/catalog?page=conversation' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "
import json,sys
for s in json.load(sys.stdin)['starters']:
    print(sorted(s.keys()), '|', s['command'], '|', s['title'], '|', s['subtitle'], '|', s['text'])"
```

C2, the same for a viewer:

```sh
curl -s 'http://localhost:3300/catalog?page=conversation' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: viewer' | python3 -c "import json,sys; print([s['command'] for s in json.load(sys.stdin)['starters']])"
```

C3, the commands beside the starters:

```sh
curl -s 'http://localhost:3300/catalog?page=conversation' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; d=json.load(sys.stdin); print(sorted(c['name'] for c in d['commands'] if c['name'] in ('explain','attention','fresh','open')), [s['command'] for s in d['starters'] if s['command'] in ('explain','attention','fresh','open')])"
```

C4, another page kind:

```sh
curl -s 'http://localhost:3300/catalog?page=analysis-editor' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; d=json.load(sys.stdin); print([s for s in d['starters'] if not s.get('title')], [c['name'] for c in d['commands'] if c['name'].startswith('start-')])"
```

C5, create a conversation:

```sh
curl -s -w '\n%{http_code}\n' -X POST http://localhost:3300/conversations -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"origin":{"path":"/","label":"Conversation"}}'
```

C6, the starter "Analyse something":

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t02-a.txt -X POST http://localhost:3300/conversations/CID1/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"I want to analyse something","context":{"page":{"path":"/conversations/CID1","label":"Conversation","kind":"conversation"}},"command":{"name":"start-analyse"}}'; grep -A1 '^event: command' /tmp/cp-e02-t02-a.txt; grep '^event: ' /tmp/cp-e02-t02-a.txt | uniq -c; curl -s http://localhost:3300/conversations/CID1 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; t=json.load(sys.stdin)['turns'][0]; print('stored:', t['command']['name'], '|', t['question'])"
```

C7, the starter "Write a report":

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t02-b.txt -X POST http://localhost:3300/conversations/CID2/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"I want to write a report","context":{"page":{"path":"/conversations/CID2","label":"Conversation","kind":"conversation"}},"command":{"name":"start-report"}}'; grep -A1 '^event: command' /tmp/cp-e02-t02-b.txt; grep '^event: ' /tmp/cp-e02-t02-b.txt | uniq -c; curl -s http://localhost:3300/conversations/CID2 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; t=json.load(sys.stdin)['turns'][0]; print('stored:', t['command']['name'], '|', t['question'])"
```

C8, the starter "Follow up on a finding":

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t02-c.txt -X POST http://localhost:3300/conversations/CID3/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"I want to follow up on a finding","context":{"page":{"path":"/conversations/CID3","label":"Conversation","kind":"conversation"}},"command":{"name":"start-follow-up"}}'; grep -A1 '^event: command' /tmp/cp-e02-t02-c.txt; grep '^event: ' /tmp/cp-e02-t02-c.txt | uniq -c; curl -s http://localhost:3300/conversations/CID3 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; t=json.load(sys.stdin)['turns'][0]; print('stored:', t['command']['name'], '|', t['question'])"
```

C9, the starter "See our data":

```sh
curl -sN --max-time 300 -o /tmp/cp-e02-t02-d.txt -X POST http://localhost:3300/conversations/CID4/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"What data do we receive and how fresh is it?","context":{"page":{"path":"/conversations/CID4","label":"Conversation","kind":"conversation"}},"command":{"name":"start-data"}}'; grep -A1 '^event: command' /tmp/cp-e02-t02-d.txt; grep '^event: ' /tmp/cp-e02-t02-d.txt | uniq -c; curl -s http://localhost:3300/conversations/CID4 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; t=json.load(sys.stdin)['turns'][0]; print('stored:', t['command']['name'], '|', t['question'])"
```

C10, a starter's command from another page kind:

```sh
curl -s -w '\n%{http_code}\n' -X POST http://localhost:3300/conversations/CID5/turns -H 'Content-Type: application/json' -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -d '{"text":"I want to analyse something","context":{"page":{"path":"/analyses","label":"Analyses","kind":"analyses"}},"command":{"name":"start-analyse"}}'; curl -s http://localhost:3300/conversations/CID5 -H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' | python3 -c "import json,sys; print('turns:', len(json.load(sys.stdin)['turns']))"
```

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run C1 | Exactly four lines, in this order, each starting with `['command', 'subtitle', 'text', 'title']`: (1) `start-analyse \| Analyse something \| Get the numbers behind a question \| I want to analyse something`; (2) `start-report \| Write a report \| Turn results into a document to share \| I want to write a report`; (3) `start-follow-up \| Follow up on a finding \| Give someone a task and track it \| I want to follow up on a finding`; (4) `start-data \| See our data \| What we receive and how fresh it is \| What data do we receive and how fresh is it?` |
| 2 | Run C2 | `['start-analyse', 'start-report', 'start-follow-up', 'start-data']` |
| 3 | Run C3 | `['attention', 'explain', 'fresh', 'open'] []` |
| 4 | Run C4 | `[] []` |
| 5 | Run C5 five times; note the ids as `CID1`, `CID2`, `CID3`, `CID4`, `CID5` | Each run ends with `201` and its body has an `id` |
| 6 | Run C6 | `event: command` followed by a `data:` line containing `"name":"start-analyse"`; in the list of events `event: turn` is first and `event: command` second; no `event: error`; the last event is `event: done` or `event: paused`; the last line is `stored: start-analyse \| I want to analyse something` |
| 7 | Run C7 | As step 6 with `"name":"start-report"` and the last line `stored: start-report \| I want to write a report` |
| 8 | Run C8 | As step 6 with `"name":"start-follow-up"` and the last line `stored: start-follow-up \| I want to follow up on a finding` |
| 9 | Run C9 | As step 6 with `"name":"start-data"` and the last line `stored: start-data \| What data do we receive and how fresh is it?` |
| 10 | Run C10 | A body with `"code":"command_not_allowed"`, then `403`, then `turns: 0` |

In the table `\|` stands for the character `|` of the printed line.

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`. A stream that ends with `event: error`, or a 4xx or 5xx answer where a stream is expected, is a failure. What the Assistant wrote in its answers is never a reason to fail.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
nothing (conversations cannot be deleted yet; the five created here stay on the slot's volume)
```
