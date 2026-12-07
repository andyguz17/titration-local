# Validation 01 · The stored model of a page analysis

Feature: `analysis-artifact` · Epic: `02-analysis-model` · Ticket: `01-page-analysis-model`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

The stack of slot 3 is up (the orchestrator starts it with stack.py). Web http://localhost:5474, titration http://localhost:5462, assistant http://localhost:3300.

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5462/health` prints `200`.

Shell preamble for every command below (typed once per shell):

```sh
T=http://localhost:5462; A=http://localhost:3300; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- None. The steps create what they need; `<ticket>` in C1 is `e02t01a`, `e02t01b` or `e02t01c` as each step says.

C1, a page analysis: `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"VAL <ticket>","conversationId":"val-<ticket>","origin":{"kind":"assistant"}}'`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Run C1 with `e02t01a`; note `id` as `A1` | The last line is `201`; the body has `"model":"page"`, `"lifecycle":"draft"`, `"revision":0`, `"page":null`, `"calculations":[]` and `"conversationId":"val-e02t01a"` |
| 2 | Run C1 again with `e02t01a` (note `A2`) and once with `e02t01b` (note `B1`) | Both end with `201` |
| 3 | `curl -s $T/analyses?conversationId=val-e02t01a "${H[@]}"` | Exactly two entries, ids `A2` then `A1` |
| 4 | `curl -s $T/analyses "${H[@]}" \| grep -c 'VAL e02t01'` | Prints `0` |
| 5 | `curl -s -o /dev/null -w '%{http_code}' $T/analyses/A1 -H 'X-Organization-Id: another-organization' -H 'X-User-Id: andy' -H 'X-User-Role: editor'` | A status that is not `200` |
| 6 | `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/pages "${H[@]}" -d '{"title":"","conversationId":"x","origin":{"kind":"assistant"}}'` | The last line is `400`; the body has `invalid_body` |
| 7 | `curl -s -w '\n%{http_code}\n' -X POST $T/analyses/A1/runs "${H[@]}" -d '{}'` and `curl -s -w '\n%{http_code}\n' $T/analyses/A1/versions "${H[@]}"` | Both end with `409` and have `analysis_is_a_page` |
| 8 | `curl -s -w '\n%{http_code}\n' -X POST $T/analyses "${H[@]}" -d '{"title":"VAL e02t01 blocks"}'`; note `id` as `K1`; then `curl -s $T/analyses/K1 "${H[@]}"` | The create ends with `201`; the read has `"model":"blocks"` |
| 9 | `curl -s -o /dev/null -w '%{http_code}' -X POST $T/analyses/pages/delete-by-conversation "${H[@]}" -d '{"conversationIds":["val-e02t01a"]}'`, twice | Prints `204` both times |
| 10 | `curl -s -o /dev/null -w '%{http_code}' $T/analyses/A1 "${H[@]}"` and the same for `B1` | `404` for `A1`, `200` for `B1` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
curl -s -o /dev/null -X DELETE $T/analyses/B1 "${H[@]}"; curl -s -o /dev/null -X DELETE $T/analyses/K1 "${H[@]}"
```
