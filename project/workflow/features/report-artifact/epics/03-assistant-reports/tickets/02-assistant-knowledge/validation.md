# Validation 02 · What the Assistant knows about reports

Feature: `report-artifact` · Epic: `03-assistant-reports` · Ticket: `02-assistant-knowledge`

The validator runs exactly these steps and nothing else. It never opens source code beyond the greps and counts written below, and never investigates a failure.

## Setup

```
The stack of slot 8 is up (the orchestrator starts it with stack.py). Web http://localhost:5974, titration http://localhost:5962, MCP http://localhost:5960, assistant http://localhost:3800.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:3800/health` prints `200`.

Offline steps run in `/home/andres/Helios/titration/.claude/worktrees/report-artifact` with the prefix `env PATH=/home/andres/.dotnet:/home/andres/.dotnet/tools:/home/andres/Helios/titration/.claude/toolchain/bin:/home/andres/.nvm/versions/node/v26.13.1/bin:/home/andres/.local/bin:/usr/local/bin:/usr/bin:/bin DOTNET_ROOT=/home/andres/.dotnet SSL_CERT_DIR=/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs`.

Shell preamble for the stack steps (typed once per shell):

```sh
T=http://localhost:5962; A=http://localhost:3800; H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: maya' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
```

## Preconditions

- Saved analysis S: `POST $T/analyses/pages` with `{"title":"VALR3-2 Saved analysis","conversationId":"valr3-2-c1","origin":{"kind":"assistant"}}` → 201, note `id` as S. `PUT $T/analyses/S/calculations/totals` with `{"language":"sql","code":"select 12 as total, 'Ward A' as ward","parameters":[],"reads":[],"change":"Added totals"}` → 200. `POST $T/analyses/S/calculations/totals/results` with `{"parameters":{}}`, then read that result until its status is `ok`. `PUT $T/analyses/S/page` with `{"source":"export default function Page() { return null; }","change":"First draft"}` → 200. `PUT $T/analyses/S/library` → 201 or 200.
- Unsaved analysis U: `POST $T/analyses/pages` with `{"title":"VALR3-2 Unsaved analysis","conversationId":"valr3-2-c2","origin":{"kind":"assistant"}}` → 201, note `id` as U; `PUT $T/analyses/U/page` as above. Do not save it.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Offline: `f=services/assistant/.agent/skills/product/report-from-analysis/SKILL.md; test -f $f && wc -l < $f; head -5 $f` | A number below `150`; the head shows `name: report-from-analysis`, a `description:` line and `kind: product` between `---` lines |
| 2 | Offline: `for t in '{{name.field}}' '::figure' '::to-write' analysis-not-in-library unknown-reference offers titration_create_page_report titration_get_page_report titration_write_page_report titration_edit_page_report titration_save_report_to_library titration_list_report_versions titration_start_from_report_version; do printf '%s ' "$t"; grep -cF -- "$t" services/assistant/.agent/skills/product/report-from-analysis/SKILL.md; done` | Every line ends with a number of `1` or more |
| 3 | Offline: `grep -rn 'set_section_text\|select_section' services/assistant --include=* --exclude-dir=node_modules --exclude-dir=dist \| wc -l` | `0` |
| 4 | Offline: `grep -c 'report-from-analysis' services/assistant/.agent/README.md` | `1` or more |
| 5 | Offline: `pnpm --filter @titration/assistant test 2>&1 \| grep -E 'Tests \|Test Files \|failed' \| tail -5` | A summary line with no `failed` |
| 6 | Offline: `pnpm --filter @titration/assistant check 2>&1 \| tail -3; echo exit=$?` | No error lines; `exit=0` (the exit of `tail`; a TypeScript or lint error would be printed above) |
| 7 | `curl -s $A/capabilities "${H[@]}" > /tmp/valr3-2-cap.json; for t in titration_create_page_report titration_get_page_report titration_write_page_report titration_edit_page_report titration_save_report_to_library titration_list_report_versions titration_start_from_report_version; do grep -c "\"$t\"" /tmp/valr3-2-cap.json; done` | Seven lines, each `1` or more |
| 8 | `curl -N -s -m 180 -X POST $A/conversations/valr3-2-c1/turns "${H[@]}" -d '{"text":"Turn this analysis into a report for the stewardship committee","context":{"page":{"path":"/conversations/valr3-2-c1","label":"Conversation","kind":"conversation"},"item":{"id":"<S>","kind":"analysis","label":"VALR3-2 Saved analysis"}}}' > /tmp/valr3-2-turn1.txt; tail -c 400 /tmp/valr3-2-turn1.txt` (waits up to 180 s) | The stream ends with a `done` event and has no `error` event |
| 9 | `curl -s $A/conversations/valr3-2-c1 "${H[@]}" > /tmp/valr3-2-c1.json; grep -o '?report=[A-Za-z0-9_-]*' /tmp/valr3-2-c1.json \| sort -u`; note the id after `?report=` as R | Exactly one distinct `?report=<id>`; and `curl -s "${H[@]}" "$T/reports/pages?conversationId=valr3-2-c1"` lists exactly one report, with that same id |
| 10 | `curl -s "${H[@]}" $T/reports/pages/<R> > /tmp/valr3-2-r.json; python3 -c "import json;d=json.load(open('/tmp/valr3-2-r.json'));s=d['source'];print(d['version'],d['analysis']['id'],sum(1 for l in s.splitlines() if l.startswith('#')),s.count('{{'))"` | Prints `1.0.0`, S, a heading count of `2` or more, and a count of `1` or more |
| 11 | Read in `/tmp/valr3-2-c1.json` the `answer` of the last turn | A text of one or two sentences (at most 3 full stops in total, no list, no heading) that does not contain the digits of any number of the analysis written as a value, other than the words "version" and its number |
| 12 | `curl -N -s -m 180 -X POST $A/conversations/valr3-2-c1/turns "${H[@]}" -d '{"text":"Shorten the summary","context":{"page":{"path":"/conversations/valr3-2-c1","label":"Conversation","kind":"conversation"},"item":{"id":"<R>","kind":"report","label":"Report","version":{"open":1,"newest":1}}}}' > /tmp/valr3-2-turn2.txt; tail -c 300 /tmp/valr3-2-turn2.txt` (waits up to 180 s) | The stream ends with a `done` event and has no `error` event |
| 13 | `curl -s "${H[@]}" $T/reports/pages/<R> \| python3 -c "import json,sys;d=json.load(sys.stdin);print(d['version'])"` | `1.1.0` |
| 14 | `curl -N -s -m 180 -X POST $A/conversations/valr3-2-c2/turns "${H[@]}" -d '{"text":"Turn this analysis into a report for the stewardship committee","context":{"page":{"path":"/conversations/valr3-2-c2","label":"Conversation","kind":"conversation"},"item":{"id":"<U>","kind":"analysis","label":"VALR3-2 Unsaved analysis"}}}' > /tmp/valr3-2-turn3.txt; curl -s $A/conversations/valr3-2-c2 "${H[@]}" > /tmp/valr3-2-c2.json; grep -c '?report=' /tmp/valr3-2-c2.json; curl -s "${H[@]}" "$T/reports/pages?conversationId=valr3-2-c2"` (waits up to 180 s) | `0`, then `[]` (no report was made for that Conversation) |
| 15 | Read the `answer` of the last turn in `/tmp/valr3-2-c2.json` | It says in plain words that the analysis has to be saved to the Library first (it contains "Library" and "sav", any letter case) |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
curl -s -X DELETE "${H[@]}" $T/reports/pages/R; curl -s -X DELETE "${H[@]}" $T/analyses/S; curl -s -X DELETE "${H[@]}" $T/analyses/U; curl -s -X DELETE "${H[@]}" $A/conversations/valr3-2-c1; curl -s -X DELETE "${H[@]}" $A/conversations/valr3-2-c2; rm -f /tmp/valr3-2-*
```
