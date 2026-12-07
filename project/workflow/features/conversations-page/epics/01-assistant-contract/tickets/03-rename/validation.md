# Validation 03 · Rename a conversation

Feature: `conversations-page` · Epic: `01-assistant-contract` · Ticket: `03-rename`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `GET http://localhost:3400/health` answers 200.

## Preconditions

- This validation runs on the finished feature and uses its own two Organizations, `validation-cp-rename` and `validation-cp-rename-other`, so nothing it reads is shared with another validation. It uses the list and delete endpoints of tickets 02 and 04 to read and to clean.
- `curl`, `jq` and `bash` are available. Shell state is not kept between commands: paste this prelude at the start of every command block.

```sh
A=http://localhost:3400; D=/tmp/validation-cp-rename; mkdir -p $D
own()   { curl -s -H 'X-Organization-Id: validation-cp-rename' -H 'X-User-Id: validator' -H 'Content-Type: application/json' "$@"; }
other() { curl -s -H 'X-Organization-Id: validation-cp-rename-other' -H 'X-User-Id: validator' -H 'Content-Type: application/json' "$@"; }
id() { sed -n "$1p" $D/ids.tsv | cut -f1; }
at() { sed -n "$1p" $D/ids.tsv | cut -f2; }
err() { jq -r -s '"\(.[0].code) \(.[1])"'; }
wipe() { for n in 1 2 3 4 5; do IDS=$("$1" "$A/conversations?limit=200" | jq -c '[.conversations[].id]'); [ "$IDS" = "[]" ] && break; "$1" -o /dev/null -X POST "$A/conversations/delete" -d "{\"ids\":$IDS}"; done; }
```

- Remove what an earlier run of this validation may have left: run `wipe own; wipe other; rm -f $D/ids.tsv; own "$A/conversations" | jq -c .total; other "$A/conversations" | jq -c .total`. It must print `0` and `0`.
- Logs are not reachable from outside the service: the `conversation.renamed` event is covered by the tests of the ticket, not by a step here.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Block 1: create conversations 1, 2 and 3 one second apart, and one in the other Organization | Three lines, each a UUID, a tab and an ISO time; then a fourth UUID |
| 2 | Block 2: rename conversation 1 with spaces around the name | `{"title":"Sepsis review, March","sameId":true,"sameUpdatedAt":true,"keys":["createdAt","id","origin","title","updatedAt"]}` and `200` |
| 3 | Block 3: read conversation 1 alone and in the list | `{"title":"Sepsis review, March","sameUpdatedAt":true}` twice, then `3 2 1` |
| 4 | Block 4: names that are not accepted | Five lines, each `invalid_title 400`; then `"Sepsis review, March"` |
| 5 | Block 5: a name of exactly 120 characters | `120 200` |
| 6 | Block 6: an id nobody has, an id outside the allowed characters, a missing header | `conversation_not_found 404`, then `invalid_conversation_id 400`, then `missing_header 400` |
| 7 | Block 7: the other Organization renames conversation 1; this Organization renames the other's conversation | `conversation_not_found 404` twice; then `120` (the length of conversation 1's title, unchanged); then `"New conversation"` |
| 8 | Block 8: rename conversation 2, which has no turn | `200` |
| 9 | Block 9: send conversation 2 its first question and wait until the command returns (up to 4 minutes) | The line printed starts with `event: turn` and ends with `event: done` |
| 10 | Block 10: read conversation 2 | `{"title":"Named by hand","turns":1,"updatedLater":true}` |
| 11 | Block 11: rename conversation 2 again after the turn | `{"title":"Named twice","sameUpdatedAt":true}` and `200` |
| 12 | Block 12: send conversation 3, never renamed, its first question and wait until the command returns (up to 4 minutes); then read it | A line that starts with `event: turn` and ends with `event: done`; then `"Reply with the single word otter."` |

### Commands

Each block starts with the prelude.

```sh
# Block 1
for n in 1 2 3; do own -X POST "$A/conversations" -d '{"origin":{"path":"/tasks","label":"Tasks"}}' | jq -r '[.id, .updatedAt] | @tsv'; sleep 1; done | tee $D/ids.tsv
other -X POST "$A/conversations" -d '{"origin":{"path":"/tasks","label":"Tasks"}}' | jq -r .id | tee $D/other-id
```

```sh
# Block 2
own -w '\n%{http_code}\n' -X PATCH "$A/conversations/$(id 1)" -d '{"title":"  Sepsis review, March  "}' \
  | jq -c --arg i "$(id 1)" --arg t "$(at 1)" 'if type == "object" then {title, sameId: (.id == $i), sameUpdatedAt: (.updatedAt == $t), keys: keys} else . end'
```

```sh
# Block 3
own "$A/conversations/$(id 1)" | jq -c --arg t "$(at 1)" '{title, sameUpdatedAt: (.updatedAt == $t)}'
own "$A/conversations" > $D/all.json
jq -c --arg i "$(id 1)" --arg t "$(at 1)" '.conversations[] | select(.id == $i) | {title, sameUpdatedAt: (.updatedAt == $t)}' $D/all.json
jq -r '.conversations[].id' $D/all.json | while read i; do grep -n -F "$i" $D/ids.tsv | cut -d: -f1; done | tr '\n' ' '; echo
```

```sh
# Block 4
LONG=$(printf 'x%.0s' $(seq 1 121))
for b in '{"title":""}' '{"title":"     "}' "{\"title\":\"$LONG\"}" '{}' '{"title":42}'; do
  own -w '\n%{http_code}\n' -X PATCH "$A/conversations/$(id 1)" -d "$b" | err
done
own "$A/conversations/$(id 1)" | jq -c .title
```

```sh
# Block 5
EXACT=$(printf 'y%.0s' $(seq 1 120))
own -w '\n%{http_code}\n' -X PATCH "$A/conversations/$(id 1)" -d "{\"title\":\"$EXACT\"}" | jq -r -s '"\(.[0].title | length) \(.[1])"'
```

```sh
# Block 6
own -w '\n%{http_code}\n' -X PATCH "$A/conversations/no-conversation-has-this-id" -d '{"title":"Any name"}' | err
own -w '\n%{http_code}\n' -X PATCH "$A/conversations/bad.id" -d '{"title":"Any name"}' | err
curl -s -w '\n%{http_code}\n' -H 'X-User-Id: validator' -H 'Content-Type: application/json' -X PATCH "$A/conversations/$(id 1)" -d '{"title":"Any name"}' | err
```

```sh
# Block 7
other -w '\n%{http_code}\n' -X PATCH "$A/conversations/$(id 1)" -d '{"title":"Taken over"}' | err
own -w '\n%{http_code}\n' -X PATCH "$A/conversations/$(cat $D/other-id)" -d '{"title":"Taken over"}' | err
own "$A/conversations/$(id 1)" | jq -c '.title | length'
other "$A/conversations/$(cat $D/other-id)" | jq -c .title
```

```sh
# Block 8
own -o /dev/null -w '%{http_code}\n' -X PATCH "$A/conversations/$(id 2)" -d '{"title":"Named by hand"}'
```

```sh
# Block 9
own -N --max-time 240 -H 'X-User-Role: editor' -X POST "$A/conversations/$(id 2)/turns" \
  -d '{"text":"Reply with the single word heron.","context":{"page":{"path":"/tasks","label":"Tasks","kind":"tasks"}}}' | grep '^event:' | tr '\n' ' '; echo
```

```sh
# Block 10
own "$A/conversations/$(id 2)" | tee $D/two.json | jq -c --arg t "$(at 2)" '{title, turns: (.turns | length), updatedLater: (.updatedAt > $t)}'
```

```sh
# Block 11
own -w '\n%{http_code}\n' -X PATCH "$A/conversations/$(id 2)" -d '{"title":"Named twice"}' \
  | jq -c --arg t "$(jq -r .updatedAt $D/two.json)" 'if type == "object" then {title, sameUpdatedAt: (.updatedAt == $t)} else . end'
```

```sh
# Block 12
own -N --max-time 240 -H 'X-User-Role: editor' -X POST "$A/conversations/$(id 3)/turns" \
  -d '{"text":"Reply with the single word otter.","context":{"page":{"path":"/tasks","label":"Tasks","kind":"tasks"}}}' | grep '^event:' | tr '\n' ' '; echo
own "$A/conversations/$(id 3)" | jq -c .title
```

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). With the prelude:

```sh
wipe own; wipe other; rm -rf $D
```
