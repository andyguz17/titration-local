# Validation NN · <Ticket title>

Feature: `<slug>` · Epic: `NN-<slug>` · Ticket: `NN-<slug>`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

One of the two, nothing else. The validator never starts, stops or kills a server, a container or a process.

Offline ticket:

```
No server is needed. Run in <absolute worktree path>.
```

Ticket against the running application (ports from `node .claude/workflow/state.js <slug> ports`):

```
The stack of slot <N> is up (the orchestrator starts it with stack.py). Web http://localhost:<web>, titration http://localhost:<titration>, assistant http://localhost:<assistant>.
```

Ready when: <what tells you it is ready, for example "GET http://localhost:<web> answers 200">.

## Preconditions

- <data or state that must exist, and how to create it from the outside>

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | <open a URL, send a request, click, type> | <exact observable result> |
| 2 | | |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

Test data only (the stack stays up for the next ticket; the orchestrator stops it).

```sh
<remove test data, or "nothing">
```
