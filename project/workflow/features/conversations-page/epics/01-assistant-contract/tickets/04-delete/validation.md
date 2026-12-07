# Validation 04 · Delete one or several conversations

Feature: `conversations-page` · Epic: `01-assistant-contract` · Ticket: `04-delete`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `GET http://localhost:3400/health` answers 200.

## Preconditions

- This validation runs on the finished feature and uses its own two Organizations, `validation-cp-delete` and `validation-cp-delete-other`, so nothing it counts is shared with another validation. It uses the list endpoint of ticket 02 to count.
- `curl`, `jq` and `bash` are available. Shell state is not kept between commands: paste this prelude at the start of every command block.

```sh
A=http://localhost:3400; D=/tmp/validation-cp-delete; mkdir -p $D
own()   { curl -s -H 'X-Organization-Id: validation-cp-delete' -H 'X-User-Id: validator' -H 'Content-Type: application/json' "$@"; }
other() { curl -s -H 'X-Organization-Id: validation-cp-delete-other' -H 'X-User-Id: validator' -H 'Content-Type: application/json' "$@"; }
id() { sed -n "$1p" $D/ids.txt; }
new() { "$1" -X POST "$A/conversations" -d '{"origin":{"path":"/tasks","label":"Tasks"}}' | jq -r .id; }
del() { own -w '\n%{http_code}\n' -X POST "$A/conversations/delete" -d "$1" | jq -r -s 'if length == 1 then "\(.[0])" else "\(.[0].code) \(.[1])" end'; }
status() { "$1" -o /dev/null -w '%{http_code}\n' "$A/conversations/$2"; }
total() { "$1" "$A/conversations" | jq -c .total; }
wipe() { for n in 1 2 3 4 5; do IDS=$("$1" "$A/conversations?limit=200" | jq -c '[.conversations[].id]'); [ "$IDS" = "[]" ] && break; "$1" -o /dev/null -X POST "$A/conversations/delete" -d "{\"ids\":$IDS}"; done; }
```

- `del '<body>'` sends the body to `POST /conversations/delete` as this validation's Organization and prints the status code alone when the answer has no body (`204`), or the error code and the status code (`conversation_not_found 404`).
- Remove what an earlier run of this validation may have left: run `wipe own; wipe other; rm -f $D/ids.txt; total own; total other`. It must print `0` and `0`.
- Logs are not reachable from outside the service: the `conversation.deleted` event is covered by the tests of the ticket, not by a step here.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Block 1: create conversations 1 to 5, and one in the other Organization | Five UUIDs, then a sixth, then `5` and `1` |
| 2 | Block 2: delete conversation 1 | `204`, then `404`, then `4` |
| 3 | Block 3: delete conversation 2 together with an id nobody has | `conversation_not_found 404`, then `200`, then `4` |
| 4 | Block 4: delete conversation 2 together with the other Organization's conversation; then the other Organization deletes conversation 2 | `conversation_not_found 404`; `200` (conversation 2), `200` (the other's conversation), `4`; then `conversation_not_found 404`; `200`, `4`, `1` |
| 5 | Block 5: lists that are not accepted | Four lines, each `invalid_request 400`; then `missing_header 400`; then `4` |
| 6 | Block 6: delete conversations 2 and 3 in one request | `204`, then `404`, `404`, then `2` |
| 7 | Block 7: delete conversation 1 again | `conversation_not_found 404`, then `2` |
| 8 | Block 8: send conversation 4 a question and wait until the command returns (up to 4 minutes); read it; delete it | A line that starts with `event: turn`; then `1` (its turns); then `204`, `404`, `1` |
| 9 | Block 9: send conversation 5 a long question and delete it as soon as the turn has started; the block takes up to one minute | `started`, then `204`, then `404`, then `0`, then `stream ended`, then (ten seconds later) `404` and `0` |
| 10 | Block 10: 200 conversations deleted in one request | `200` (created), then `204`, then `0` |

### Commands

Each block starts with the prelude.

```sh
# Block 1
for n in 1 2 3 4 5; do new own; done | tee $D/ids.txt
new other | tee $D/other-id
total own; total other
```

```sh
# Block 2
del "{\"ids\":[\"$(id 1)\"]}"; status own "$(id 1)"; total own
```

```sh
# Block 3
del "{\"ids\":[\"$(id 2)\",\"no-conversation-has-this-id\"]}"; status own "$(id 2)"; total own
```

```sh
# Block 4
del "{\"ids\":[\"$(id 2)\",\"$(cat $D/other-id)\"]}"; status own "$(id 2)"; status other "$(cat $D/other-id)"; total own
other -w '\n%{http_code}\n' -X POST "$A/conversations/delete" -d "{\"ids\":[\"$(id 2)\"]}" | jq -r -s '"\(.[0].code) \(.[1])"'
status own "$(id 2)"; total own; total other
```

```sh
# Block 5
del '{"ids":[]}'; del '{}'; del "{\"ids\":\"$(id 2)\"}"; del "$(jq -nc '{ids: [range(201) | "id-\(.)"]}')"
curl -s -w '\n%{http_code}\n' -H 'X-User-Id: validator' -H 'Content-Type: application/json' -X POST "$A/conversations/delete" -d "{\"ids\":[\"$(id 2)\"]}" | jq -r -s '"\(.[0].code) \(.[1])"'
total own
```

```sh
# Block 6
del "{\"ids\":[\"$(id 2)\",\"$(id 3)\"]}"; status own "$(id 2)"; status own "$(id 3)"; total own
```

```sh
# Block 7
del "{\"ids\":[\"$(id 1)\"]}"; total own
```

```sh
# Block 8
own -N --max-time 240 -H 'X-User-Role: editor' -X POST "$A/conversations/$(id 4)/turns" \
  -d '{"text":"Reply with the single word otter.","context":{"page":{"path":"/tasks","label":"Tasks","kind":"tasks"}}}' | grep '^event:' | tr '\n' ' '; echo
own "$A/conversations/$(id 4)" | jq -c '.turns | length'
del "{\"ids\":[\"$(id 4)\"]}"; status own "$(id 4)"; total own
```

```sh
# Block 9
own -N --max-time 240 -H 'X-User-Role: editor' -X POST "$A/conversations/$(id 5)/turns" \
  -d '{"text":"Write the numbers from 1 to 600 in words, one per line, and nothing else.","context":{"page":{"path":"/tasks","label":"Tasks","kind":"tasks"}}}' > $D/stream.txt 2>/dev/null &
TURN=$!
for n in $(seq 1 40); do grep -q '^event: turn' $D/stream.txt && break; sleep 0.5; done
grep -q '^event: turn' $D/stream.txt && echo started || echo 'not started'
del "{\"ids\":[\"$(id 5)\"]}"; status own "$(id 5)"; total own
for n in $(seq 1 60); do kill -0 $TURN 2>/dev/null || break; sleep 0.5; done
kill -0 $TURN 2>/dev/null && echo 'stream still open' || echo 'stream ended'
sleep 10; status own "$(id 5)"; total own
```

```sh
# Block 10
for n in $(seq 1 200); do new own; done > $D/many.txt; wc -l < $D/many.txt
del "$(jq -R . $D/many.txt | jq -sc '{ids: .}')"; total own
```

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it). With the prelude:

```sh
kill $(jobs -p) 2>/dev/null; wipe own; wipe other; rm -rf $D
```
