# Epic 01 · Tasks in the service

Feature: `tasks-page` · Status: see `state.json`

## Goal

`services/titration` stores tasks for the Organization and answers the seven actions of the contract: create, get, list with status, search and counts, set status, add a note, update, and search things to point at. A task survives a restart of the service.

## Why this is one testable unit

Everything is observable with `curl` against the service: status codes, JSON fields and counts. No page is needed.

## Start

```sh
python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-page up
```

Open: `http://localhost:5362/health`. Ready when: it answers 200. The web of the slot is `http://localhost:5374`.

## Scenarios

`TS` is `bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh`.

### S1 · Create and read a task

- Given: the stack is up
- When: `ID=$($TS new "MAN01 call the lab")`, then `$TS field $ID "(d['line'], d['status'], d['assignedTo']['name'], d['reference'], d['activity'][0]['kind'])"`
- Then: `('MAN01 call the lab', 'open', 'Maya Okafor', None, 'created')`

### S2 · Status, note and the list

- Given: S1
- When: `$TS status $ID in-progress`, then `$TS status $ID done`, then `$TS field $ID "(d['status'], d['done']['by']['name'], [a['kind'] for a in d['activity']])"`
- Then: `200`, `200`, then `('done', 'Maya Okafor', ['created', 'started', 'done'])`; `$TS ids done MAN01` prints the id

### S3 · It survives a restart

- Given: S2
- When: `python3 /home/andres/Helios/titration/.claude/workflow/stack.py tasks-page down`, then `up` again, then `$TS field $ID "d['status']"`
- Then: `done`

### S4 · Things to point at

- Given: an analysis exists (create one from Analyses › New analysis if the library is empty)
- When: `curl -s -G http://localhost:5362/tasks/references --data-urlencode "q=<three letters of its name>" -H 'X-Organization-Id: northgate-health'`
- Then: the answer lists that analysis with `"kind":"analysis"`, its id and its name

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-store-create-get` | L | none | The tasks table, the person in the caller context, `CreateTask`, `GetTask` |
| `02-list-tasks` | M | `01-store-create-get` | `ListTasks` with status, search, counts, to-do and due tomorrow |
| `03-status-and-notes` | M | `01-store-create-get` | `SetTaskStatus` (Done, Reopen) and `AddTaskNote`, each a line in Activity |
| `04-update-task` | S | `03-status-and-notes` | `UpdateTask` with one Activity line per changed field |
| `05-search-references` | M | `01-store-create-get` | `SearchTaskReferences` over analyses, transforms and sources |
