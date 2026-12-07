# Validation 01 · Rename a conversation in place

Feature: `conversations-page` · Epic: `03-rename` · Ticket: `01-rename-in-place`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 4 is up (the orchestrator starts it with stack.py). Web http://localhost:5574, titration http://localhost:5562, assistant http://localhost:3400.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5574` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3400/health` prints `200`.

## Preconditions

- Browser window 1440 px wide, menu expanded. Other validations create and delete conversations on this stack at the same time: only rows whose name starts with "VAL0301" are read.
- Paste these lines at the start of every shell command of this validation (the identity is the one the web sends):

```sh
A=http://localhost:3400
H=(-H "X-Organization-Id: northgate-health" -H "X-User-Id: maya" -H "X-User-Role: editor" -H "Content-Type: application/json")
new() { curl -s -X POST $A/conversations "${H[@]}" -d '{"origin":{"path":"/conversations","label":"Conversations"}}' | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])"; }
name() { curl -s -o /dev/null -w '%{http_code}\n' -X PATCH $A/conversations/$1 "${H[@]}" -d "{\"title\":\"$2\"}"; }
titles() { curl -s -G $A/conversations --data-urlencode "q=VAL0301" --data-urlencode "limit=200" "${H[@]}" | python3 -c "import json,sys; print(sorted(c['title'] for c in json.load(sys.stdin)['conversations']))"; }
wipe() { J=$(curl -s -G $A/conversations --data-urlencode "q=VAL0301" --data-urlencode "limit=200" "${H[@]}" | python3 -c "import json,sys; print(json.dumps({'ids':[c['id'] for c in json.load(sys.stdin)['conversations']]}))"); [ "$J" = '{"ids": []}' ] || curl -s -o /dev/null -w '%{http_code}\n' -X POST $A/conversations/delete "${H[@]}" -d "$J"; }
```

- Run `wipe` once (leftovers of an earlier run).
- A conversation with a first question: `R=$(new)`; then send one question and wait until the command returns (up to 180 s; the answer itself does not matter): `curl -s -o /dev/null --max-time 180 -X POST $A/conversations/$R/turns "${H[@]}" -d '{"text":"VAL0301 say only the word OK","context":{"page":{"path":"/conversations","label":"Conversations","kind":"home"}}}'`; then `name $R "VAL0301 first name"` prints `200`.
- A second conversation: `K=$(new)`; `name $K "VAL0301 keep"` prints `200`.
- `titles` prints `['VAL0301 first name', 'VAL0301 keep']`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open http://localhost:5574/conversations | The heading "Conversations" is shown |
| 2 | Type `VAL0301` in the search box (placeholder "Search by name or by what was asked") | Exactly two rows: "VAL0301 first name" with "VAL0301 say only the word OK" under the name, and "VAL0301 keep"; the count on All is 2 |
| 3 | Put the pointer on the row "VAL0301 first name" | A button named "Rename" is visible in that row beside the name; the row "VAL0301 keep" shows no visible "Rename" button |
| 4 | Click that "Rename" button | In the place of the name there is a text field named "Name of the conversation" with the value "VAL0301 first name"; it has the focus; its `maxlength` attribute is `120`; "VAL0301 say only the word OK" is still shown under it |
| 5 | Press Escape | No text field in the row; the row reads "VAL0301 first name" |
| 6 | Double click the name "VAL0301 first name" | The field "Name of the conversation" is open with the value "VAL0301 first name" and has the focus |
| 7 | Empty the field | The field is empty |
| 8 | Press Enter | The field is still open and empty |
| 9 | Run `titles` | `['VAL0301 first name', 'VAL0301 keep']` |
| 10 | Type `VAL0301 second name` in the field | The field's value is "VAL0301 second name" |
| 11 | Press Enter | No text field in the row; without a reload the row reads "VAL0301 second name" with "VAL0301 say only the word OK" under it; no row reads "VAL0301 first name"; the count on All is 2 |
| 12 | Run `titles` | `['VAL0301 keep', 'VAL0301 second name']` |
| 13 | Read the rows of Recent in the menu | No row reads "VAL0301 first name" |
| 14 | Focus the checkbox whose accessible name is "Select VAL0301 keep" (Playwright `page.getByRole('checkbox', { name: 'Select VAL0301 keep' }).focus()`; the element with the role need not be an `input`) | The checkbox of the row "VAL0301 keep" has the focus |
| 15 | Press Tab | The focus is on a button named "Rename" inside the row "VAL0301 keep" and that button is visible |
| 16 | Press Enter | The field "Name of the conversation" is open with the value "VAL0301 keep" |
| 17 | Replace the field's text with `VAL0301 kept by leaving` | The field's value is "VAL0301 kept by leaving" |
| 18 | Click the heading "Conversations" | No text field on the page; the row reads "VAL0301 kept by leaving" |
| 19 | Run `titles` | `['VAL0301 kept by leaving', 'VAL0301 second name']` |
| 20 | Reload the page | The heading "Conversations" is shown |
| 21 | Type `VAL0301` in the search box | Exactly two rows: "VAL0301 second name" and "VAL0301 kept by leaving" |
| 22 | In /home/andres/Helios/titration/.claude/worktrees/conversations-page run `pnpm --filter @titration/web test -- src/shell/ConversationsRename.test.tsx` | Exit code 0; the output lists `ConversationsRename.test.tsx` as passed with no failed test (it covers the failed rename with "The name could not be saved.", Esc after it, and the new name in Recent) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
wipe   # with the lines of Preconditions pasted first; prints 204
```
