# Validation 05 · Loading, the service out of reach, and a task that does not exist

Feature: `tasks-page` · Epic: `02-tasks-page` · Ticket: `05-loading-and-error`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

```
The stack of slot 2 is up (the orchestrator starts it with stack.py). Web http://localhost:5374, titration http://localhost:5362, assistant http://localhost:3200.
```

Ready when: `curl -s -o /dev/null -w '%{http_code}' http://localhost:5374` prints `200`.

The validator never stops a service. A failing or slow service is simulated in the browser by overriding `window.fetch` for task requests; each override is one `browser_evaluate`.

## Preconditions

- `TS="bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh"; A=$($TS new "VAL0205 still here"); echo $A`.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | Open `http://localhost:5374/tasks` and wait for the row "VAL0205 still here" | The row is listed |
| 2 | Evaluate once: `(() => { const f = window.fetch; window.__f = f; window.fetch = (u, o) => String(u.url ?? u).includes('/tasks') ? new Promise(() => {}) : f(u, o); })()`, then choose the In progress filter | The head "Tasks", Mine and Team and the three filter items are visible; the list shows skeleton rows; the text "Nothing for you right now" is absent |
| 3 | Evaluate once: `(() => { window.fetch = (u, o) => String(u.url ?? u).includes('/tasks') ? Promise.resolve(new Response('{"code":"database_unavailable","message":"x","correlationId":"x"}', { status: 503, headers: { 'Content-Type': 'application/json' } })) : window.__f(u, o); })()`, then choose the Done filter | The list shows "Could not load tasks." and a Retry button; the head, Mine and Team and the filter are still visible |
| 4 | Evaluate once: `(() => { window.fetch = window.__f; })()`, then choose Open and, if the notice is still shown, click Retry | The row "VAL0205 still here" is listed; the page did not reload (evaluating `typeof window.__f` prints `function`) |
| 5 | Evaluate once: `(() => { window.fetch = (u, o) => /\/tasks\/[^?\/]+$/.test(String(u.url ?? u)) ? Promise.resolve(new Response('{"code":"database_unavailable","message":"x","correlationId":"x"}', { status: 503, headers: { 'Content-Type': 'application/json' } })) : window.__f(u, o); })()`, then click the row "VAL0205 still here" | The right side shows "Could not load this task." and Retry; the row is still listed |
| 6 | Evaluate once: `(() => { window.fetch = window.__f; })()`, then click Retry on the right | The title "VAL0205 still here" is shown on the right |
| 7 | Open `http://localhost:5374/tasks?task=no-such-task` | The right side says "This task does not exist." with a link "All tasks"; the list still shows "VAL0205 still here" |
| 8 | Click "All tasks" | The address is `http://localhost:5374/tasks` with no `task` |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
bash /home/andres/Helios/titration/.claude/workflow/features/tasks-page/tasks.sh close VAL0205
```
