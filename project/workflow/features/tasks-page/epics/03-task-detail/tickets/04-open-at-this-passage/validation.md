# Validation 04 · A report opens at the section named in the link

Feature: `tasks-page` · Epic: `03-task-detail` · Ticket: `04-open-at-this-passage`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure. It never starts, stops or kills a server, a container or a process.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200, catalog http://localhost:6206.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

## Preconditions

- Run every command in one shell after: `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; T=http://localhost:5362; O='X-Organization-Id: northgate-health'; J='Content-Type: application/json'`. `H` below means `-H "$O" -H "$J"`.
- A finished run of the published analysis `tests-pending-at-discharge` exists, id RUN: read `curl -s $T/reports/sources/analyses/tests-pending-at-discharge/runs -H "$O"`; if `runs` is empty, send `curl -s -X POST -H "$O" -H "$J" -H "Idempotency-Key: $(uuidgen)" -d '{}' $T/analyses/tests-pending-at-discharge/runs` once (409 `run_in_progress` is fine) and read the list again every 15 seconds for up to 10 minutes. RUN is `runs[0].id`.
- A draft report: `curl -s -X POST -H "$O" -H "$J" -H "Idempotency-Key: $(uuidgen)" -d '{"templateId":"executive-briefing","analysisId":"tests-pending-at-discharge","runId":"RUN","title":"VAL0304 Briefing"}' $T/reports > /tmp/val0304.json`. RID is its `id`; SID is the `id` of the section whose `title` is "Three findings" (`python3 -c "import json;d=json.load(open('/tmp/val0304.json'));print(d['id'],[s['id'] for s in d['sections'] if s['title']=='Three findings'][0])"`).
- A task: `A=$($TS new "VAL0304 at a section" "" '{"kind":"report","label":"VAL0304 Briefing","href":"/reports/RID?section=SID","id":"RID","version":"1.0.0","quote":"VAL0304 a quoted sentence","section":"Three findings"}')` with RID and SID replaced.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/reports/RID?section=SID` | The address becomes `http://localhost:5374/reports/RID/editor?section=SID` and the section "Three findings" is the one open for editing |
| 2 | Open `http://localhost:5374/reports/RID/document?section=SID` | The heading "Three findings" is inside the visible part of the window |
| 3 | Open `http://localhost:5374/reports/RID?section=nope` | The report "VAL0304 Briefing" opens; no error text shows |
| 4 | Open `http://localhost:5374/tasks?task=<the task's id>` and click "Open at this passage" | The address becomes `http://localhost:5374/reports/RID/editor?section=SID` and the section "Three findings" is the one open for editing |
| 5 | Open `http://localhost:5374/reports/RID` | The address becomes `http://localhost:5374/reports/RID/editor` and the report opens as before |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0304; rm -f /tmp/val0304.json
# the draft report "VAL0304 Briefing" stays: reports have no delete in this feature's scope
```
