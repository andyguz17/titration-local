# Validation 02 · The list of conversations: first question, search, dates, pages, total

Feature: `conversations-page` · Epic: `01-assistant-contract` · Ticket: `02-list`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `GET http://localhost:3400/health` answers 200.

## Preconditions

- This validation runs on the finished feature and uses its own two Organizations, `validation-cp-list` and `validation-cp-list-other`, so nothing it counts is shared with another validation. It uses the rename and delete endpoints of tickets 03 and 04 to prepare and to clean.
- `curl`, `jq` and `bash` are available. Shell state is not kept between commands: paste this prelude at the start of every command block.

```sh
A=http://localhost:3400; D=/tmp/validation-cp-list; mkdir -p $D
own()   { curl -s -H 'X-Organization-Id: validation-cp-list' -H 'X-User-Id: validator' -H 'Content-Type: application/json' "$@"; }
other() { curl -s -H 'X-Organization-Id: validation-cp-list-other' -H 'X-User-Id: validator' -H 'Content-Type: application/json' "$@"; }
id() { sed -n "$1p" $D/ids.tsv | cut -f1; }
at() { sed -n "$1p" $D/ids.tsv | cut -f2; }
show() { tee $D/last.json | jq -c '{total, count: (.conversations | length), next: (.nextCursor != null)}'; jq -r '.conversations[].id' $D/last.json | while read i; do grep -n -F "$i" $D/ids.tsv | cut -d: -f1; done | tr '\n' ' '; echo; }
wipe() { for n in 1 2 3 4 5; do IDS=$("$1" "$A/conversations?limit=200" | jq -c '[.conversations[].id]'); [ "$IDS" = "[]" ] && break; "$1" -o /dev/null -X POST "$A/conversations/delete" -d "{\"ids\":$IDS}"; done; }
```

- `show` prints two lines for a list answer: a summary `{"total":…,"count":…,"next":…}` (`next` is true when `nextCursor` is a string) and the conversations in the order answered, each as its number (1 is the first conversation created in step 2, 5 the last).
- Remove what an earlier run of this validation may have left, then confirm both Organizations are empty: run `wipe own; wipe other; rm -f $D/ids.tsv; own "$A/conversations" | jq -c .total; other "$A/conversations" | jq -c .total`. It must print `0` and `0`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Block 1: the empty list | `{"conversations":[],"nextCursor":null,"total":0}` and `200` |
| 2 | Block 2: create five conversations one second apart, and one in the other Organization | Five lines, each a UUID, a tab and an ISO time; then a sixth UUID |
| 3 | Block 3: the whole list | `{"total":5,"count":5,"next":false}` and `5 4 3 2 1` |
| 4 | Block 4: the fields of the first entry | `["createdAt","firstQuestion","id","item","origin","page","selection","title","turnCount","updatedAt"]`, then `null`, then `0`, then `"New conversation"` |
| 5 | Block 5: three pages of two | `{"total":5,"count":2,"next":true}` and `5 4`; `{"total":5,"count":2,"next":true}` and `3 2`; `{"total":5,"count":1,"next":false}` and `1` |
| 6 | Block 6: the date range | `{"total":3,"count":3,"next":false}` and `5 4 3`; `{"total":2,"count":2,"next":false}` and `2 1`; `{"total":2,"count":2,"next":false}` and `3 2`; `{"total":4,"count":2,"next":true}` and `5 4` |
| 7 | Block 7: send a first question to conversation 1 and wait until the command returns (up to 4 minutes) | The line printed starts with `event: turn` |
| 8 | Block 8: rename conversation 1 and conversation 2 | `200` and `200` |
| 9 | Block 9: conversation 1 in the list | `{"title":"Renamed for the list check","firstQuestion":"Reply with the single word walrus.","turnCount":1}` and `5` |
| 10 | Block 10: search | `{"total":1,"count":1,"next":false}` and `1`; `{"total":1,"count":1,"next":false}` and `2`; `{"total":0,"count":0,"next":false}` and an empty line; `{"total":0,"count":0,"next":false}` and an empty line |
| 11 | Block 11: search with dates | `{"total":0,"count":0,"next":false}` and an empty line; `{"total":1,"count":1,"next":false}` and `2` |
| 12 | Block 12: bad parameters | Six lines, each `invalid_request true 400` |
| 13 | Block 13: missing header | `missing_header 400` |
| 14 | Block 14: the other Organization | `{"total":1,"count":1,"next":false}` and an empty line; then `{"total":0,"count":0,"next":false}` and an empty line |
| 15 | Block 15: 200 more conversations, then the default page, the page of 200 and the rest | `200`; then `{"total":205,"count":50,"next":true}`; then `{"total":205,"count":200,"next":true}`; then `{"total":205,"count":5,"next":false}`; then `205` |

### Commands

Each block starts with the prelude.

```sh
# Block 1
own -w '\n%{http_code}\n' "$A/conversations" | jq -c -S .
```

```sh
# Block 2
for n in 1 2 3 4 5; do own -X POST "$A/conversations" -d '{"origin":{"path":"/tasks","label":"Tasks"}}' | jq -r '[.id, .updatedAt] | @tsv'; sleep 1; done | tee $D/ids.tsv
other -X POST "$A/conversations" -d '{"origin":{"path":"/tasks","label":"Tasks"}}' | jq -r .id | tee $D/other-id
```

```sh
# Block 3
own "$A/conversations" | show
```

```sh
# Block 4
own "$A/conversations" > $D/all.json
jq -c '.conversations[0] | keys' $D/all.json; jq -c '.conversations[0].firstQuestion, .conversations[0].turnCount, .conversations[0].title' $D/all.json
```

```sh
# Block 5
own "$A/conversations?limit=2" | show; C=$(jq -r .nextCursor $D/last.json)
own -G "$A/conversations" --data-urlencode "limit=2" --data-urlencode "cursor=$C" | show; C=$(jq -r .nextCursor $D/last.json)
own -G "$A/conversations" --data-urlencode "limit=2" --data-urlencode "cursor=$C" | show
```

```sh
# Block 6
own -G "$A/conversations" --data-urlencode "updatedFrom=$(at 3)" | show
own -G "$A/conversations" --data-urlencode "updatedTo=$(at 3)" | show
own -G "$A/conversations" --data-urlencode "updatedFrom=$(at 2)" --data-urlencode "updatedTo=$(at 4)" | show
own -G "$A/conversations" --data-urlencode "updatedFrom=$(at 2)" --data-urlencode "limit=2" | show
```

```sh
# Block 7
own -N --max-time 240 -H 'X-User-Role: editor' -X POST "$A/conversations/$(id 1)/turns" \
  -d '{"text":"Reply with the single word walrus.","context":{"page":{"path":"/tasks","label":"Tasks","kind":"tasks"}}}' | grep '^event:' | tr '\n' ' '; echo
```

```sh
# Block 8
own -o /dev/null -w '%{http_code}\n' -X PATCH "$A/conversations/$(id 1)" -d '{"title":"Renamed for the list check"}'
own -o /dev/null -w '%{http_code}\n' -X PATCH "$A/conversations/$(id 2)" -d '{"title":"Heron Summary"}'
```

```sh
# Block 9
own "$A/conversations" > $D/all.json
jq -c --arg i "$(id 1)" '.conversations[] | select(.id == $i) | {title, firstQuestion, turnCount}' $D/all.json; jq -c .total $D/all.json
```

```sh
# Block 10
own "$A/conversations?q=WALRUS" | show
own "$A/conversations?q=heron" | show
own "$A/conversations?q=no-conversation-says-this" | show
own "$A/conversations?q=%25" | show
```

```sh
# Block 11
own -G "$A/conversations" --data-urlencode "q=heron" --data-urlencode "updatedTo=$(at 2)" | show
own -G "$A/conversations" --data-urlencode "q=heron" --data-urlencode "updatedFrom=$(at 2)" --data-urlencode "updatedTo=$(at 3)" | show
```

```sh
# Block 12
for p in 'limit=0' 'limit=201' 'limit=abc' 'updatedFrom=yesterday' 'updatedTo=2026-13-45' 'cursor=not-a-cursor'; do
  own -w '\n%{http_code}\n' "$A/conversations?$p" | jq -r -s '"\(.[0].code) \(.[0].correlationId != null) \(.[1])"'
done
```

```sh
# Block 13
curl -s -w '\n%{http_code}\n' -H 'X-User-Id: validator' "$A/conversations" | jq -r -s '"\(.[0].code) \(.[1])"'
```

```sh
# Block 14
other "$A/conversations" | show
other "$A/conversations?q=heron" | show
```

```sh
# Block 15
for n in $(seq 1 200); do own -o /dev/null -X POST "$A/conversations" -d '{"origin":{"path":"/tasks","label":"Tasks"}}'; done; echo 200
own "$A/conversations" | jq -c '{total, count: (.conversations | length), next: (.nextCursor != null)}'
own "$A/conversations?limit=200" | tee $D/page.json | jq -c '{total, count: (.conversations | length), next: (.nextCursor != null)}'
own -G "$A/conversations" --data-urlencode "limit=200" --data-urlencode "cursor=$(jq -r .nextCursor $D/page.json)" | tee $D/rest.json | jq -c '{total, count: (.conversations | length), next: (.nextCursor != null)}'
jq -r '.conversations[].id' $D/page.json $D/rest.json | sort -u | wc -l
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
