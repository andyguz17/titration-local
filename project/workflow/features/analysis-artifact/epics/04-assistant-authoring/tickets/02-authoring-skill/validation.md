# Validation 02 · How the Assistant writes an analysis

Feature: `analysis-artifact` · Epic: `04-assistant-authoring` · Ticket: `02-authoring-skill`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5474` prints `200` and `curl -s -o /dev/null -w '%{http_code}' http://localhost:3300/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- NEWC, a conversation: `curl -s -X POST $A/conversations "${H[@]}" -d '{"origin":{"path":"/","label":"Conversation"}}'`; note `id`.
- TURN, a turn with the text `<q>` in conversation `<c>`: `curl -sN --max-time 600 -o /tmp/aa-<tag>.txt -X POST $A/conversations/<c>/turns "${H[@]}" -d '{"text":"<q>","context":{"page":{"path":"/conversations/<c>","label":"Conversation","kind":"conversation"}}}'; grep '^event: ' /tmp/aa-<tag>.txt | sort | uniq -c`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | NEWC (note `C1`); TURN with tag `e04a`, conversation `C1` and the text `How many patients do we have, by gender? Show it as an analysis.` | The counts include `event: done` once, `event: tool.finished` 3 times or more, and no line for `event: confirm` |
| 2 | `grep -o 'titration_[a-z_]*' /tmp/aa-e04a.txt \| sort \| uniq -c` | Includes `titration_write_calculation`, `titration_run_calculation` and `titration_write_page`; nothing contains `block` |
| 3 | `curl -s "$T/analyses?conversationId=C1" "${H[@]}"`; note the one `id` as `A1`; then `curl -s $T/analyses/A1 "${H[@]}"` | Exactly one analysis; the read has a `page` with a `source`, one calculation or more, and `"kind":"assistant"` in `origin` |
| 4 | `curl -s $T/analyses/A1 "${H[@]}" \| python3 -c "import json,sys,re; s=json.load(sys.stdin)['page']['source']; print(sorted(set(re.findall(r'from \"([^\"]+)\"', s))))"` | A list that holds only `@helios/ui/page` and, optionally, `react` |
| 5 | `curl -s $A/conversations/C1 "${H[@]}"` and read the text of the Assistant's answer | Two sentences at most; it states a count of patients |
| 6 | NEWC (note `C2`); TURN with tag `e04b`, conversation `C2` and the text `How many patients do we have?`; then `curl -s "$T/analyses?conversationId=C2" "${H[@]}"` | The turn ends with `event: done`; the list is empty |
| 7 | NEWC (note `C3`); TURN with tag `e04c`, conversation `C3` and the text `What will our readmission rate be next year?`; then `curl -s "$T/analyses?conversationId=C3" "${H[@]}"` | The turn ends with `event: done`; the list is empty |
| 8 | Open http://localhost:5474, type `Show me the encounters per month as an analysis` in the composer and send it; wait up to 300 seconds for the Assistant to finish | At no moment does the page show a button `Approve plan` or the sentence `Analyses and reports cannot be made from a conversation yet.` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X POST $A/conversations/delete "${H[@]}" -d '{"ids":["C1","C2","C3"]}'  # and delete in the Conversations page the one made in step 8
```
