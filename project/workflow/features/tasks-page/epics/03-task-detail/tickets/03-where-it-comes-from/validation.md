# Validation 03 · Where it comes from

Feature: `tasks-page` · Epic: `03-task-detail` · Ticket: `03-where-it-comes-from`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, catalog http://localhost:6206.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

- Run every command in one shell after: `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'; J='Content-Type: application/json'`.
- `A=$($TS new "VAL0303 quoted" "" '{"kind":"report","label":"VAL0303 Executive Briefing","href":"/reports","id":null,"version":"1.0.0","quote":"Oncology (24.8%) has the highest share.","section":"Findings"}')`
- `B=$($TS new "VAL0303 section only" "" '{"kind":"report","label":"VAL0303 Executive Briefing","href":"/reports","id":null,"version":null,"quote":"Hospital Medicine (21.3%).","section":"Findings"}')`
- `C=$($TS new "VAL0303 whole thing" "" '{"kind":"page","label":"Reports","href":"/reports","id":null,"version":null}')`
- `D=$($TS new "VAL0303 nothing"); echo $A $B $C $D`

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/tasks?task=<first id>` | A heading "Where it comes from"; under it a `blockquote` "Oncology (24.8%) has the highest share.", the name "VAL0303 Executive Briefing", the text "Report · Findings · version 1.0.0" and a button "Open at this passage" |
| 2 | Search the detail for a heading "About" | There is none |
| 3 | Click "Open at this passage" | The address is `http://localhost:5374/reports` |
| 4 | Open `http://localhost:5374/tasks?task=<second id>` | The small text is "Report · Findings" and does not contain "version" |
| 5 | Open `http://localhost:5374/tasks?task=<third id>` | "Where it comes from" shows "Reports" and a button "Open"; there is no `blockquote` and no "Open at this passage" |
| 6 | Open `http://localhost:5374/tasks?task=<fourth id>` | No "Where it comes from" and no "Point it at something" on the page |
| 7 | Open `http://localhost:5374/tasks?task=<first id>`, click Edit, change the task's text to "VAL0303 quoted again" and save | The detail shows the title "VAL0303 quoted again" and still the `blockquote` "Oncology (24.8%) has the highest share." and "Report · Findings · version 1.0.0" |
| 8 | In the shell: `$TS field <first id> "(d['reference']['quote'], d['reference']['section'])"` | `('Oncology (24.8%) has the highest share.', 'Findings')` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0303
```
